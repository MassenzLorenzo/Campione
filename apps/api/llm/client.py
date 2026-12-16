"""Client unico per i modelli: retry con backoff, timeout, concorrenza limitata, cache e costi.

Uso tipico, una run alla volta:

    client = build_client()                 # da llm.factory, legge le variabili d'ambiente
    result = await client.chat(ChatRequest(messages=(Message("user", "..."),), seed=42))
    totals = client.ledger.totals()         # da salvare sulla run
"""

import asyncio
import random
from collections.abc import Awaitable, Callable, Sequence
from decimal import Decimal
from typing import TypeVar

from llm.cache import ResultCache, cache_key
from llm.errors import LLMTimeoutError, TransientLLMError
from llm.ledger import CallRecord, RunLedger
from llm.pricing import cost_usd, has_price
from llm.providers import ChatProvider, EmbedProvider
from llm.types import ChatRequest, ChatResult, EmbedResult, Usage

T = TypeVar("T")
_ZERO = Decimal(0)

# Only complete answers go in the cache: a cut or refused answer should be retried next time.
CACHEABLE_STOP_REASONS = frozenset({"end_turn", "stop_sequence"})


class LLMClient:
    def __init__(
        self,
        chat_provider: ChatProvider,
        embed_provider: EmbedProvider,
        *,
        cache: ResultCache | None = None,
        ledger: RunLedger | None = None,
        max_concurrency: int = 8,
        timeout_s: float = 120.0,
        max_attempts: int = 4,
        backoff_base_s: float = 1.0,
        backoff_max_s: float = 30.0,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
        rng: random.Random | None = None,
    ) -> None:
        if max_concurrency < 1 or max_attempts < 1:
            raise ValueError("max_concurrency e max_attempts devono essere almeno 1")
        self.chat_provider = chat_provider
        self.embed_provider = embed_provider
        self.cache = cache
        self.ledger = ledger or RunLedger()
        self._semaphore = asyncio.Semaphore(max_concurrency)
        self._timeout_s = timeout_s
        self._max_attempts = max_attempts
        self._backoff_base_s = backoff_base_s
        self._backoff_max_s = backoff_max_s
        self._sleep = sleep
        self._rng = rng or random.Random()

    async def chat(self, request: ChatRequest) -> ChatResult:
        provider = self.chat_provider
        key = cache_key(provider.name, provider.model, request)
        if self.cache is not None and (hit := self.cache.get(key)) is not None:
            self._record("chat", hit.model, 0, 0, cached=True, attempts=0)
            return ChatResult(hit.text, hit.model, hit.usage, hit.stop_reason, cached=True)

        result, attempts = await self._call_with_retry(lambda: provider.chat(request))
        self._record(
            "chat",
            result.model,
            result.usage.input_tokens,
            result.usage.output_tokens,
            cached=False,
            attempts=attempts,
            requested_model=provider.model,
        )
        if self.cache is not None and result.stop_reason in CACHEABLE_STOP_REASONS:
            self.cache.set(key, result)
        return result

    async def chat_many(self, requests: Sequence[ChatRequest]) -> list[ChatResult]:
        """Run many calls in parallel, at most `max_concurrency` at a time, in input order."""
        return list(await asyncio.gather(*(self.chat(r) for r in requests)))

    async def embed(self, texts: Sequence[str]) -> EmbedResult:
        provider = self.embed_provider
        result, attempts = await self._call_with_retry(lambda: provider.embed(texts))
        self._record(
            "embed", result.model, result.usage.input_tokens, 0, cached=False, attempts=attempts
        )
        return result

    def _record(
        self,
        kind: str,
        model: str,
        input_tokens: int,
        output_tokens: int,
        *,
        cached: bool,
        attempts: int,
        requested_model: str | None = None,
    ) -> None:
        # Never fail after a paid call: an unknown fallback model is priced as the requested one.
        priced_as = model if has_price(model) or requested_model is None else requested_model
        cost = _ZERO if cached else cost_usd(priced_as, Usage(input_tokens, output_tokens))
        self.ledger.add(
            CallRecord(kind, model, input_tokens, output_tokens, cost, cached, attempts, priced_as)
        )

    async def _call_with_retry(self, call: Callable[[], Awaitable[T]]) -> tuple[T, int]:
        for attempt in range(1, self._max_attempts + 1):
            try:
                async with self._semaphore:
                    return await self._with_timeout(call), attempt
            except TransientLLMError:
                if attempt == self._max_attempts:
                    raise
            await self._sleep(self._backoff_s(attempt))
        raise AssertionError("unreachable")  # the loop either returns or raises

    async def _with_timeout(self, call: Callable[[], Awaitable[T]]) -> T:
        try:
            return await asyncio.wait_for(call(), timeout=self._timeout_s)
        except TimeoutError as error:
            raise LLMTimeoutError(
                f"Il modello non ha risposto entro {self._timeout_s:g} secondi"
            ) from error

    def _backoff_s(self, attempt: int) -> float:
        """Exponential backoff with jitter: 1, 2, 4, 8 … seconds, capped, times 0.5–1."""
        ceiling = min(self._backoff_max_s, self._backoff_base_s * 2 ** (attempt - 1))
        jitter: float = 0.5 + self._rng.random() / 2
        return float(ceiling) * jitter
