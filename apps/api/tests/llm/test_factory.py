from pathlib import Path

import pytest

from llm.cache import FileCache, MemoryCache
from llm.errors import LLMConfigError
from llm.factory import build_client
from llm.providers.anthropic import AnthropicProvider
from llm.providers.fake import FakeProvider
from llm.settings import LLMSettings

LLM_VARIABLES = ("LLM_PROVIDER", "LLM_MODEL", "LLM_CACHE_DIR", "ANTHROPIC_API_KEY")


@pytest.fixture(autouse=True)
def _clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in LLM_VARIABLES:
        monkeypatch.delenv(name, raising=False)


def _settings() -> LLMSettings:
    return LLMSettings(_env_file=None)


def test_default_is_the_fake_provider_with_memory_cache() -> None:
    client = build_client(_settings())
    assert isinstance(client.chat_provider, FakeProvider)
    assert isinstance(client.embed_provider, FakeProvider)
    assert isinstance(client.cache, MemoryCache)


def test_one_variable_switches_to_anthropic(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "chiave-di-prova")
    client = build_client(_settings())
    assert isinstance(client.chat_provider, AnthropicProvider)
    assert client.chat_provider.model == "claude-opus-5-5"


def test_model_is_configurable(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    monkeypatch.setenv("LLM_MODEL", "claude-haiku-5-5")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "chiave-di-prova")
    assert build_client(_settings()).chat_provider.model == "claude-haiku-5-5"


def test_model_without_a_price_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    monkeypatch.setenv("LLM_MODEL", "modello-senza-prezzo")
    with pytest.raises(LLMConfigError):
        build_client(_settings())


def test_cache_dir_turns_on_the_file_cache(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("LLM_CACHE_DIR", str(tmp_path / "cache"))
    assert isinstance(build_client(_settings()).cache, FileCache)


def test_empty_values_from_env_example_count_as_not_set() -> None:
    example = Path(__file__).resolve().parents[2] / ".env.example"
    settings = LLMSettings(_env_file=example)
    assert settings.llm_provider == "fake"
    assert settings.anthropic_api_key is None
    assert settings.llm_cache_dir is None
    assert settings.llm_eur_per_usd is None
