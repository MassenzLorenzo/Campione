"""Provider finto per test e prove in locale: niente rete, niente costi, risposte ripetibili.

Può simulare errori temporanei, errori permanenti e lentezza, per provare retry e timeout.
"""

import asyncio
import hashlib
from collections.abc import Sequence
from dataclasses import asdict

from llm.errors import PermanentLLMError, TransientLLMError
from llm.types import ChatRequest, ChatResult, EmbedResult, Usage

FAKE_MODEL = "fake"
EMBED_DIMENSIONS = 8


def _digest(*parts: str) -> bytes:
    return hashlib.sha256("\x1f".join(parts).encode("utf-8")).digest()


def _count_tokens(text: str) -> int:
    return len(text.split())


class FakeProvider:
    name = "fake"
    model = FAKE_MODEL

    def __init__(
        self,
        *,
        transient_failures: int = 0,
        permanent_failure: bool = False,
        delay_s: float = 0.0,
        stop_reason: str = "end_turn",
    ) -> None:
        self._transient_failures = transient_failures
        self._permanent_failure = permanent_failure
        self._delay_s = delay_s
        self._stop_reason = stop_reason
        self.calls = 0
        self.in_flight = 0
        self.max_in_flight = 0

    async def _simulate(self) -> None:
        self.calls += 1
        self.in_flight += 1
        self.max_in_flight = max(self.max_in_flight, self.in_flight)
        try:
            if self._delay_s:
                await asyncio.sleep(self._delay_s)
            if self._permanent_failure:
                raise PermanentLLMError("Errore permanente simulato")
            if self._transient_failures > 0:
                self._transient_failures -= 1
                raise TransientLLMError("Errore temporaneo simulato")
        finally:
            self.in_flight -= 1

    async def chat(self, request: ChatRequest) -> ChatResult:
        await self._simulate()
        prompt = repr(asdict(request))
        text = f"Risposta finta {_digest(prompt).hex()[:12]}"
        input_tokens = sum(_count_tokens(m.content) for m in request.messages)
        input_tokens += _count_tokens(request.system or "")
        return ChatResult(
            text=text,
            model=self.model,
            usage=Usage(input_tokens=input_tokens, output_tokens=_count_tokens(text)),
            stop_reason=self._stop_reason,
        )

    async def embed(self, texts: Sequence[str]) -> EmbedResult:
        await self._simulate()
        vectors = tuple(tuple(b / 255 for b in _digest(text)[:EMBED_DIMENSIONS]) for text in texts)
        tokens = sum(_count_tokens(t) for t in texts)
        return EmbedResult(vectors=vectors, model=self.model, usage=Usage(input_tokens=tokens))
