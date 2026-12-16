"""Percorso del test: salvataggio dello step raggiunto (APP-02), sul database di prova."""

import uuid
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, delete
from sqlalchemy.orm import Session, sessionmaker

from db.models import Test
from db.session import get_session
from main import app

PRODOTTO = {
    "nome": "Biscotti integrali al farro",
    "categoria": "food",
    "descrizione": "Biscotti integrali con farro e miele, senza olio di palma.",
    "confezione": "Sacchetto da 300 g",
    "prezzo_indicativo": 4.5,
    "canale_vendita": "e-commerce del brand",
}


@pytest.fixture
def client(engine: Engine) -> Iterator[TestClient]:
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    def test_session() -> Iterator[Session]:
        with factory() as session:
            yield session

    app.dependency_overrides[get_session] = test_session
    yield TestClient(app)
    app.dependency_overrides.clear()
    with factory() as session:
        session.execute(delete(Test))
        session.commit()


@pytest.fixture
def test_id(client: TestClient) -> str:
    response = client.post("/test", json=PRODOTTO)
    assert response.status_code == 201
    value: str = response.json()["id"]
    return value


def _avanza(client: TestClient, test_id: str, step: int) -> int:
    response = client.put(f"/test/{test_id}/step", json={"step": step})
    assert response.status_code == 200, response.text
    value: int = response.json()["step_corrente"]
    return value


def test_avanti_salva_lo_step_raggiunto(client: TestClient, test_id: str) -> None:
    assert _avanza(client, test_id, 2) == 2
    assert _avanza(client, test_id, 3) == 3

    test = client.get(f"/test/{test_id}").json()
    assert test["step_corrente"] == 3
    assert test["prodotto"]["nome"] == PRODOTTO["nome"]


def test_tornare_indietro_non_perde_gli_step_fatti(client: TestClient, test_id: str) -> None:
    for step in (2, 3, 4):
        _avanza(client, test_id, step)

    assert _avanza(client, test_id, 2) == 4
    assert client.get(f"/test/{test_id}").json()["step_corrente"] == 4


def test_non_si_puo_saltare_uno_step(client: TestClient, test_id: str) -> None:
    response = client.put(f"/test/{test_id}/step", json={"step": 3})

    assert response.status_code == 409
    assert "step 1" in response.json()["detail"]
    assert client.get(f"/test/{test_id}").json()["step_corrente"] == 1


def test_si_arriva_fino_allo_step_8(client: TestClient, test_id: str) -> None:
    for step in range(2, 9):
        assert _avanza(client, test_id, step) == step


@pytest.mark.parametrize("step", [0, 9, -1])
def test_step_fuori_dal_percorso_risponde_422(client: TestClient, test_id: str, step: int) -> None:
    response = client.put(f"/test/{test_id}/step", json={"step": step})

    assert response.status_code == 422


@pytest.mark.parametrize("test_id_sbagliato", [str(uuid.uuid4()), "non-un-uuid"])
def test_test_inesistente_risponde_404(client: TestClient, test_id_sbagliato: str) -> None:
    response = client.put(f"/test/{test_id_sbagliato}/step", json={"step": 2})

    assert response.status_code == 404
