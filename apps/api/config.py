"""Impostazioni dell'API, lette dalle variabili d'ambiente o dal file .env."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

PSYCOPG_SCHEME = "postgresql+psycopg://"
PLAIN_SCHEMES = ("postgresql://", "postgres://")


def normalize_database_url(url: str) -> str:
    """Make SQLAlchemy use psycopg 3 with the URLs that Neon, Supabase and Railway give out."""
    for scheme in PLAIN_SCHEMES:
        if url.startswith(scheme):
            return PSYCOPG_SCHEME + url.removeprefix(scheme)
    return url


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str

    @property
    def sqlalchemy_url(self) -> str:
        return normalize_database_url(self.database_url)


@lru_cache
def get_settings() -> Settings:
    return Settings()


class CorsSettings(BaseSettings):
    """Domini del sito che possono chiamare l'API dal browser.

    Oggi il sito chiama l'API solo dal server di Next.js, quindi di default è tutto chiuso.
    `CORS_ORIGINS`: domini separati da virgola. `CORS_ORIGIN_REGEX`: per le anteprime di
    Vercel, che cambiano indirizzo a ogni PR. Separate da `Settings` perché non servono
    al database: l'app si avvia anche senza.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    cors_origins: str = ""
    cors_origin_regex: str | None = None

    @property
    def origins(self) -> list[str]:
        return [o.strip().rstrip("/") for o in self.cors_origins.split(",") if o.strip()]
