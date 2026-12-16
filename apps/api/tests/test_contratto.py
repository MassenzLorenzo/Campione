from typing import Any

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from main import app
from schemas.comuni import Percentuale, ValoreConIntervallo
from scripts.esporta_openapi import OPENAPI_PATH, render_openapi

client = TestClient(app)

PRODOTTO_VALIDO = {
    "nome": "Crema mani al fico",
    "categoria": "beauty",
    "descrizione": "Crema mani nutriente con estratto di fico.",
    "confezione": "Tubetto da 75 ml",
    "prezzo_indicativo": 14,
    "canale_vendita": "e-commerce",
}
COSTI_VALIDI = {
    "costo_unitario": 3.5,
    "iva_percento": 22,
    "commissioni_percento": 5,
    "spedizione": 0,
    "costi_lancio": 4000,
}

ENDPOINT_DEL_CONTRATTO: list[tuple[str, str, dict[str, Any] | None, str]] = [
    ("PUT", "/test/t1/prezzo", {"prezzo": 14}, "S3-01"),
    ("POST", "/test/t1/pricing", None, "S3-01"),
    ("GET", "/test/t1/pricing", None, "S3-01"),
    ("POST", "/test/t1/compreresti", None, "S4-01"),
    ("GET", "/test/t1/compreresti", None, "S4-01"),
    ("PUT", "/test/t1/margini", COSTI_VALIDI, "S5-01"),
    ("GET", "/test/t1/review", None, "S7-01"),
    ("POST", "/test/t1/scenari", {"nome": "Scenario B", "prezzo": 12}, "S7-02"),
    ("GET", "/test/t1/scenari", None, "S7-02"),
    ("GET", "/run/r1", None, "MOT-03"),
]

# Già implementati: hanno i loro test (tests/test_prodotto.py, tests/test_target.py).
PATH_IMPLEMENTATI = {
    "/test",
    "/test/{test_id}",
    "/test/{test_id}/prodotto",
    "/test/{test_id}/step",
    "/test/{test_id}/target",
}


@pytest.mark.parametrize(("method", "path", "body", "issue"), ENDPOINT_DEL_CONTRATTO)
def test_endpoint_non_ancora_implementati_rispondono_501(
    method: str, path: str, body: dict[str, Any] | None, issue: str
) -> None:
    response = client.request(method, path, json=body)

    assert response.status_code == 501
    assert issue in response.json()["detail"]


def test_ogni_path_del_contratto_e_coperto_dai_test() -> None:
    paths = set(app.openapi()["paths"]) - {"/health"}
    covered = {
        p.replace("/test/t1", "/test/{test_id}").replace("/run/r1", "/run/{run_id}")
        for _, p, _, _ in ENDPOINT_DEL_CONTRATTO
    }

    assert paths == covered | PATH_IMPLEMENTATI


def test_input_non_valido_risponde_422_prima_del_501() -> None:
    response = client.post("/test", json={**PRODOTTO_VALIDO, "prezzo_indicativo": -1})

    assert response.status_code == 422


def test_openapi_json_e_aggiornato() -> None:
    """Se fallisce: uv run python -m scripts.esporta_openapi, poi rigenera i tipi in apps/web."""
    assert OPENAPI_PATH.read_text(encoding="utf-8") == render_openapi(app.openapi())


def test_percentuale_valida() -> None:
    p = Percentuale.model_validate(
        {"valore": 42, "intervallo": {"min": 36, "max": 48}, "affidabilita": {"livello": "media"}}
    )

    assert p.affidabilita.livello == "media"


@pytest.mark.parametrize(
    "dati",
    [
        {"valore": 42, "intervallo": {"min": 36, "max": 48}},  # manca l'affidabilità
        {"valore": 42, "affidabilita": {"livello": "media"}},  # manca l'intervallo
        {"valore": 50, "intervallo": {"min": 36, "max": 48}, "affidabilita": {"livello": "alta"}},
        {"valore": 99, "intervallo": {"min": 95, "max": 101}, "affidabilita": {"livello": "alta"}},
        {"valore": 42, "intervallo": {"min": 36, "max": 48}, "affidabilita": {"livello": "ottima"}},
    ],
)
def test_percentuale_non_valida(dati: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        Percentuale.model_validate(dati)


def test_intervallo_con_min_maggiore_di_max() -> None:
    with pytest.raises(ValidationError):
        ValoreConIntervallo.model_validate({"valore": 5, "intervallo": {"min": 6, "max": 4}})
