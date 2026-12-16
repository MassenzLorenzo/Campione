"""GET /run/{id}: lo stato che il frontend chiede ogni 2 secondi."""

import uuid
from collections.abc import Callable, Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, sessionmaker

from db.session import get_session
from jobs import coda
from jobs.esecuzione import esegui_run
from main import app
from tests.jobs.conftest import EsecutoreFinto


@pytest.fixture
def client(factory: sessionmaker[Session]) -> Iterator[TestClient]:
    def sessione_di_prova() -> Iterator[Session]:
        with factory() as session:
            yield session

    app.dependency_overrides[get_session] = sessione_di_prova
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_una_run_appena_creata_e_in_coda(
    client: TestClient, nuova_run: Callable[..., uuid.UUID]
) -> None:
    run_id = nuova_run()

    risposta = client.get(f"/run/{run_id}")

    assert risposta.status_code == 200
    assert risposta.json() == {
        "id": str(run_id),
        "tipo": "compreresti",
        "stato": "in_coda",
        "avanzamento": 0.0,
        "errore": None,
        "seed": 42,
        "modello": "finto",
        "versione_prompt": "v0",
        "costo_eur": 0.0,
    }


def test_una_run_finita_mostra_avanzamento_e_costo(
    client: TestClient,
    factory: sessionmaker[Session],
    nuova_run: Callable[..., uuid.UUID],
) -> None:
    run_id = nuova_run()
    with factory() as session:
        coda.prendi_prossima(session)
    esegui_run(factory, run_id, {"compreresti": EsecutoreFinto()})

    corpo = client.get(f"/run/{run_id}").json()

    assert corpo["stato"] == "completata"
    assert corpo["avanzamento"] == 100
    assert corpo["costo_eur"] == pytest.approx(0.0123)


@pytest.mark.parametrize("run_id", [str(uuid.uuid4()), "non-un-id"])
def test_una_run_che_non_esiste_risponde_404(client: TestClient, run_id: str) -> None:
    risposta = client.get(f"/run/{run_id}")

    assert risposta.status_code == 404
    assert risposta.json() == {"detail": "Simulazione non trovata."}
