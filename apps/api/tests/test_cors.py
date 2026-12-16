"""CORS: chiuso di default, aperto solo ai domini configurati (INF-04)."""

import pytest
from fastapi.testclient import TestClient

from config import CorsSettings
from main import create_app

SITO = "https://campione.vercel.app"
ANTEPRIMA = "https://campione-git-inf-04-lorenzo.vercel.app"
ALTRO = "https://esempio.it"


def _cors(origins: str = "", regex: str | None = None) -> CorsSettings:
    return CorsSettings(_env_file=None, cors_origins=origins, cors_origin_regex=regex)


def _allow_origin(client: TestClient, origin: str) -> str | None:
    response = client.get("/health", headers={"Origin": origin})
    return response.headers.get("access-control-allow-origin")


def test_senza_configurazione_nessun_dominio_e_ammesso(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CORS_ORIGINS", raising=False)
    monkeypatch.delenv("CORS_ORIGIN_REGEX", raising=False)
    client = TestClient(create_app(_cors()))

    assert _allow_origin(client, SITO) is None


def test_ammette_solo_i_domini_elencati() -> None:
    client = TestClient(create_app(_cors(origins=f" {SITO}/ , http://localhost:3000")))

    assert _allow_origin(client, SITO) == SITO
    assert _allow_origin(client, "http://localhost:3000") == "http://localhost:3000"
    assert _allow_origin(client, ALTRO) is None


def test_le_anteprime_passano_con_la_regex() -> None:
    regex = r"https://campione-[a-z0-9-]+\.vercel\.app"
    client = TestClient(create_app(_cors(regex=regex)))

    assert _allow_origin(client, ANTEPRIMA) == ANTEPRIMA
    assert _allow_origin(client, ALTRO) is None


def test_legge_i_domini_dall_ambiente(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CORS_ORIGINS", f"{SITO},http://localhost:3000")

    assert CorsSettings(_env_file=None).origins == [SITO, "http://localhost:3000"]
