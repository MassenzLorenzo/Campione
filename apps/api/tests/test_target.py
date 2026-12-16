"""Step 2 · API del target (S2-01), sul database di prova."""

import uuid
from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, delete, select
from sqlalchemy.orm import Session, sessionmaker

from db.models import Target as TargetRow
from db.models import Test
from db.session import get_session
from main import app
from motore.target import PANEL_ITALIA

PRODOTTO = {
    "nome": "Crema mani al fico",
    "categoria": "beauty",
    "descrizione": "Crema mani nutriente con estratto di fico.",
    "confezione": "Tubetto da 75 ml",
    "prezzo_indicativo": 14,
    "canale_vendita": "e-commerce del brand",
}
STRETTO = {"fasce_eta": ["75-79"], "sessi": ["M"], "ripartizioni": ["isole"]}


@pytest.fixture
def factory(engine: Engine) -> Iterator[sessionmaker[Session]]:
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    def test_session() -> Iterator[Session]:
        with factory() as session:
            yield session

    app.dependency_overrides[get_session] = test_session
    yield factory
    app.dependency_overrides.clear()
    with factory() as session:
        session.execute(delete(Test))
        session.commit()


@pytest.fixture
def client(factory: sessionmaker[Session]) -> TestClient:
    return TestClient(app)


@pytest.fixture
def test_id(client: TestClient) -> str:
    response = client.post("/test", json=PRODOTTO)
    assert response.status_code == 201
    value: str = response.json()["id"]
    return value


def _put(client: TestClient, test_id: str, target: dict[str, Any]) -> dict[str, Any]:
    response = client.put(f"/test/{test_id}/target", json=target)
    assert response.status_code == 200, response.text
    body: dict[str, Any] = response.json()
    return body


def test_senza_target_salvato_tutta_italia(client: TestClient, test_id: str) -> None:
    target = client.get(f"/test/{test_id}/target").json()

    assert target["profili_totali"] == PANEL_ITALIA
    assert target["avviso"] is None
    assert [c["etichetta"] for c in target["per_area"]] == [
        "Nord-ovest",
        "Nord-est",
        "Centro",
        "Sud",
        "Isole",
    ]


def test_salva_e_rilegge_il_target(client: TestClient, test_id: str) -> None:
    scelto = {"fasce_eta": ["25-34", "35-44"], "sessi": ["F"], "quinti_reddito": [3, 4]}

    salvato = _put(client, test_id, scelto)

    assert salvato == client.get(f"/test/{test_id}/target").json()
    assert {k: salvato[k] for k in scelto} == scelto
    assert salvato["ripartizioni"] == []
    assert 0 < salvato["profili_totali"] < PANEL_ITALIA
    assert [c["etichetta"] for c in salvato["per_eta"]] == ["25–34 anni", "35–44 anni"]
    assert sum(c["profili"] for c in salvato["per_eta"]) == salvato["profili_totali"]
    assert sum(c["profili"] for c in salvato["per_area"]) == salvato["profili_totali"]


def test_salva_filtri_e_numero_di_profili_nel_database(
    client: TestClient, test_id: str, factory: sessionmaker[Session]
) -> None:
    _put(client, test_id, {"ripartizioni": ["sud"]})
    salvato = _put(client, test_id, {"ripartizioni": ["centro"]})

    with factory() as session:
        rows = session.scalars(select(TargetRow)).all()
    assert len(rows) == 1
    assert rows[0].filtri["ripartizioni"] == ["centro"]
    assert rows[0].n_profili == salvato["profili_totali"]


def test_target_stretto_ha_un_avviso(client: TestClient, test_id: str) -> None:
    target = _put(client, test_id, STRETTO)

    assert target["profili_totali"] == 1
    assert target["avviso"].startswith("Con questo target c'è spazio solo per 1 cliente simulato:")


def test_avviso_al_plurale(client: TestClient, test_id: str) -> None:
    target = _put(client, test_id, {"fasce_eta": ["75-79"]})

    assert 1 < target["profili_totali"] < 50
    assert f"solo per {target['profili_totali']} clienti simulati:" in target["avviso"]


@pytest.mark.parametrize(
    "target",
    [
        {"fasce_eta": ["30-39"]},
        {"sessi": ["donne"]},
        {"ripartizioni": ["nord_ovest"]},
        {"quinti_reddito": [0]},
        {"quinti_reddito": [6]},
    ],
)
def test_valori_non_ammessi_rispondono_422(
    client: TestClient, test_id: str, target: dict[str, Any]
) -> None:
    assert client.put(f"/test/{test_id}/target", json=target).status_code == 422


@pytest.mark.parametrize("method", ["GET", "PUT"])
def test_test_inesistente_risponde_404(client: TestClient, method: str) -> None:
    body: dict[str, Any] | None = {} if method == "PUT" else None

    response = client.request(method, f"/test/{uuid.uuid4()}/target", json=body)

    assert response.status_code == 404
    assert response.json()["detail"] == "Test non trovato."
