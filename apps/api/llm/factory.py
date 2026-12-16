"""Costruisce il client dalle impostazioni: cambiare provider vuol dire cambiare una variabile."""

from pathlib import Path

from llm.cache import FileCache, MemoryCache, ResultCache
from llm.client import LLMClient
from llm.errors import LLMConfigError
from llm.ledger import RunLedger
from llm.pricing import has_price
from llm.providers import ChatProvider, EmbedProvider
from llm.providers.fake import FakeProvider
from llm.settings import LLMSettings


def build_chat_provider(settings: LLMSettings) -> ChatProvider:
    if settings.llm_provider == "fake":
        return FakeProvider()
    if settings.llm_provider == "anthropic":
        if not has_price(settings.llm_model):
            raise LLMConfigError(
                f"Il modello {settings.llm_model!r} non è nel listino di llm/pricing.py: "
                "senza prezzo non si può calcolare il costo della run"
            )
        # Imported here so that the SDK loads only when this provider is chosen.
        from llm.providers.anthropic import AnthropicProvider

        key = settings.anthropic_api_key
        return AnthropicProvider(
            settings.llm_model,
            api_key=key.get_secret_value() if key else None,
            timeout_s=settings.llm_timeout_s,
        )
    raise LLMConfigError(f"Provider sconosciuto: {settings.llm_provider!r}")


def build_embed_provider(settings: LLMSettings) -> EmbedProvider:
    if settings.embed_provider == "fake":
        return FakeProvider()
    raise LLMConfigError(f"Provider di embedding sconosciuto: {settings.embed_provider!r}")


def build_cache(settings: LLMSettings) -> ResultCache:
    if settings.llm_cache_dir:
        return FileCache(Path(settings.llm_cache_dir))
    return MemoryCache()


def build_client(
    settings: LLMSettings | None = None, *, ledger: RunLedger | None = None
) -> LLMClient:
    """One client per run: its ledger holds the calls and costs of that run."""
    settings = settings or LLMSettings()
    return LLMClient(
        build_chat_provider(settings),
        build_embed_provider(settings),
        cache=build_cache(settings),
        ledger=ledger,
        max_concurrency=settings.llm_max_concurrency,
        timeout_s=settings.llm_timeout_s,
        max_attempts=settings.llm_max_attempts,
    )
