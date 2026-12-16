import asyncio
import random
from decimal import Decimal
from pathlib import Path

import pytest

from llm.cache import FileCache, MemoryCache, ResultCache
from llm.client import LLMClient
from llm.errors import LLMTimeoutError, PermanentLLMError, TransientLLMError
from llm.providers.fake import FakeProvider
from llm.types import ChatRequest, ChatResult, Message, Usage


def _request(text: str = "Cosa ne pensi di questa crema?", seed: int = 42) -> ChatRequest:
    return ChatRequest(messages=(Message("user", text),), system="Sei un cliente.", seed=seed)


class _Sleeps:
    """Records backoff waits instead of sleeping, so tests run instantly."""

    def __init__(self) -> None:
        self.waits: list[float] = []

    async def __call__(self, seconds: float) -> None:
        self.waits.append(seconds)


def _client(
    provider: FakeProvider,
    *,
    cache: ResultCache | None = None,
    sleep: _Sleeps | None = None,
    max_attempts: int = 4,
    max_concurrency: int = 8,
    timeout_s: float = 120.0,
    backoff_base_s: float = 1.0,
    backoff_max_s: float = 30.0,
) -> LLMClient:
    return LLMClient(
        provider,
        provider,
        cache=cache,
        sleep=sleep or _Sleeps(),
        rng=random.Random(0),
        max_attempts=max_attempts,
        max_concurrency=max_concurrency,
        timeout_s=timeout_s,
        backoff_base_s=backoff_base_s,
        backoff_max_s=backoff_max_s,
    )


def test_same_request_and_seed_give_same_answer() -> None:
    first = asyncio.run(_client(FakeProvider()).chat(_request(seed=1)))
    second = asyncio.run(_client(FakeProvider()).chat(_request(seed=1)))
    other_seed = asyncio.run(_client(FakeProvider()).chat(_request(seed=2)))
    assert first.text == second.text
    assert first.text != other_seed.text


def test_cache_answers_the_second_identical_call_without_calling_the_provider() -> None:
    provider = FakeProvider()
    client = _client(provider, cache=MemoryCache())

    async def run() -> tuple[ChatResult, ChatResult]:
        return await client.chat(_request()), await client.chat(_request())

    first, second = asyncio.run(run())
    assert provider.calls == 1
    assert (first.cached, second.cached) == (False, True)
    assert second.text == first.text
    assert client.ledger.totals().n_chiamate == 1
    assert client.ledger.cache_hits == 1


def test_file_cache_survives_a_new_client(tmp_path: Path) -> None:
    asyncio.run(_client(FakeProvider(), cache=FileCache(tmp_path)).chat(_request()))
    provider = FakeProvider()
    result = asyncio.run(_client(provider, cache=FileCache(tmp_path)).chat(_request()))
    assert result.cached
    assert provider.calls == 0


def test_cut_or_refused_answers_are_not_cached() -> None:
    provider = FakeProvider(stop_reason="max_tokens")
    client = _client(provider, cache=MemoryCache())
    asyncio.run(client.chat(_request()))
    asyncio.run(client.chat(_request()))
    assert provider.calls == 2


def test_transient_errors_are_retried_with_growing_backoff() -> None:
    provider = FakeProvider(transient_failures=2)
    sleeps = _Sleeps()
    client = _client(provider, sleep=sleeps, max_attempts=4, backoff_base_s=1.0)
    asyncio.run(client.chat(_request()))
    assert provider.calls == 3
    assert client.ledger.records[0].attempts == 3
    assert client.ledger.retries == 2
    assert len(sleeps.waits) == 2
    assert 0.5 <= sleeps.waits[0] <= 1.0
    assert 1.0 <= sleeps.waits[1] <= 2.0


def test_backoff_never_goes_over_the_maximum() -> None:
    provider = FakeProvider(transient_failures=5)
    sleeps = _Sleeps()
    client = _client(provider, sleep=sleeps, max_attempts=6, backoff_max_s=3.0)
    asyncio.run(client.chat(_request()))
    assert max(sleeps.waits) <= 3.0


def test_gives_up_after_max_attempts() -> None:
    provider = FakeProvider(transient_failures=10)
    client = _client(provider, max_attempts=3)
    with pytest.raises(TransientLLMError):
        asyncio.run(client.chat(_request()))
    assert provider.calls == 3
    assert client.ledger.totals().n_chiamate == 0


def test_permanent_errors_are_not_retried() -> None:
    provider = FakeProvider(permanent_failure=True)
    with pytest.raises(PermanentLLMError):
        asyncio.run(_client(provider, max_attempts=4).chat(_request()))
    assert provider.calls == 1


def test_slow_calls_time_out_and_are_retried() -> None:
    provider = FakeProvider(delay_s=1.0)
    client = _client(provider, timeout_s=0.01, max_attempts=2)
    with pytest.raises(LLMTimeoutError):
        asyncio.run(client.chat(_request()))
    assert provider.calls == 2


def test_parallel_calls_respect_the_concurrency_limit_and_keep_order() -> None:
    provider = FakeProvider(delay_s=0.01)
    client = _client(provider, max_concurrency=3)
    requests = [_request(seed=seed) for seed in range(12)]
    results = asyncio.run(client.chat_many(requests))
    assert provider.max_in_flight == 3
    expected = [asyncio.run(_client(FakeProvider()).chat(r)).text for r in requests]
    assert [r.text for r in results] == expected


class _PricedProvider:
    """Answers like a paid model, to check the cost arithmetic."""

    name = "test"
    model = "claude-haiku-5-5"

    async def chat(self, request: ChatRequest) -> ChatResult:
        usage = Usage(input_tokens=1_000_000, output_tokens=2_000_000)
        return ChatResult("ok", self.model, usage, "end_turn")


def test_ledger_sums_tokens_and_cost_per_run() -> None:
    client = LLMClient(_PricedProvider(), FakeProvider())
    asyncio.run(client.chat_many([_request(seed=1), _request(seed=2)]))
    totals = client.ledger.totals()
    assert totals.n_chiamate == 2
    assert totals.token_input == 2_000_000
    assert totals.token_output == 4_000_000
    # Haiku 5.5 over 100,000 prompt tokens: 0.50 $ in + 2.50 $ out per million.
    assert totals.costo_usd == Decimal("2") * (Decimal("0.50") + 2 * Decimal("2.50"))


def test_embeddings_are_deterministic_and_recorded() -> None:
    client = _client(FakeProvider())
    first = asyncio.run(client.embed(["crema viso", "pasta"]))
    second = asyncio.run(client.embed(["crema viso", "pasta"]))
    assert first.vectors == second.vectors
    assert len(first.vectors) == 2
    assert first.vectors[0] != first.vectors[1]
    assert [r.kind for r in client.ledger.records] == ["embed", "embed"]


def test_invalid_limits_are_rejected() -> None:
    with pytest.raises(ValueError):
        LLMClient(FakeProvider(), FakeProvider(), max_concurrency=0)


class _FallbackProvider:
    """Requested model with a price; the server-side fallback answers with one without."""

    name = "test"
    model = "claude-opus-5-5"

    async def chat(self, request: ChatRequest) -> ChatResult:
        usage = Usage(input_tokens=1_000_000, output_tokens=0)
        return ChatResult("ok", "modello-di-riserva", usage, "end_turn")


def test_unpriced_fallback_model_is_priced_as_the_requested_one() -> None:
    client = LLMClient(_FallbackProvider(), FakeProvider())
    result = asyncio.run(client.chat(_request()))
    record = client.ledger.records[0]
    assert result.model == "modello-di-riserva"
    assert (record.model, record.priced_as) == ("modello-di-riserva", "claude-opus-5-5")
    assert client.ledger.totals().costo_usd == Decimal("4")
