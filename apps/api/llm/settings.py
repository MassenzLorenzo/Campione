"""Impostazioni del livello llm, dalle variabili d'ambiente o dal file .env.

Separate da `config.Settings` perché non servono al database: il motore si prova da CLI
anche senza Postgres.
"""

from decimal import Decimal
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_MODEL = "claude-opus-5-5"


class LLMSettings(BaseSettings):
    # Empty values in .env (as in .env.example) count as "not set".
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_ignore_empty=True)

    # Chat provider. "fake" is the default so nothing calls a real model by mistake.
    llm_provider: Literal["fake", "anthropic"] = "fake"
    llm_model: str = DEFAULT_MODEL
    # Embedding provider: only "fake" for now; the local MiniLM model (ADR 0003) comes with MOT-02.
    embed_provider: Literal["fake"] = "fake"

    llm_max_concurrency: int = Field(default=8, ge=1)
    llm_timeout_s: float = Field(default=120.0, gt=0)
    llm_max_attempts: int = Field(default=4, ge=1)
    # Folder for the answer cache. Empty: cache in memory, valid only for the current process.
    llm_cache_dir: str | None = None
    # Dollar-to-euro rate for costo_eur, with its source and date in the deploy notes.
    # Empty: costs stay in dollars only.
    llm_eur_per_usd: Decimal | None = Field(default=None, gt=0)

    # Empty: the SDK looks for ANTHROPIC_API_KEY in the environment or an `ant auth login` profile.
    anthropic_api_key: SecretStr | None = None
