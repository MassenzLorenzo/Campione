"""Step 1 · API della scheda prodotto (S1-01), sul database di prova."""

import uuid
from collections.abc import Iterator
from typing import Any

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Engine, delete, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from db.models import Test
from db.session import get_session
from main import app

PRODOTTO = {
    "nome": "Crema spalmabile al pistacchio",
    "categoria": "food",
    "descrizione": "Crema dolce spalmabile con pistacchio, senza olio di palma.",
    "confezione": "Vasetto di vetro da 200 g",
    "prezzo_indicativo": 6.9,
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


def _crea(client: TestClient, **modifiche: Any) -> dict[str, Any]:
    response = client.post("/test", json={**PRODOTTO, **modifiche})
    assert response.status_code == 201, response.text
    body: dict[str, Any] = response.json()
    return body


def test_crea_test_dalla_scheda_prodotto(client: TestClient) -> None:
    test = _crea(client)

    assert test["step_corrente"] == 1
    assert test["prezzo_scelto"] is None
    assert test["prodotto"] == {**PRODOTTO, "id": test["prodotto"]["id"], "immagine_url": None}


def test_legge_il_test_creato(client: TestClient) -> None:
    creato = _crea(client, immagine_url="https://example.com/vasetto.jpg")

    letto = client.get(f"/test/{creato['id']}")

    assert letto.status_code == 200
    assert letto.json() == creato


def test_modifica_la_scheda_prodotto(client: TestClient) -> None:
    creato = _crea(client)
    nuova = {**PRODOTTO, "prezzo_indicativo": 7.5, "confezione": "Vasetto da 350 g"}

    modificato = client.put(f"/test/{creato['id']}/prodotto", json=nuova)

    assert modificato.status_code == 200
    assert modificato.json()["prezzo_indicativo"] == 7.5
    assert modificato.json()["id"] == creato["prodotto"]["id"]
    assert (
        client.get(f"/test/{creato['id']}").json()["prodotto"]["confezione"] == "Vasetto da 350 g"
    )


def test_prezzo_salvato_con_due_decimali(client: TestClient) -> None:
    creato = _crea(client, prezzo_indicativo=6.899)

    assert creato["prodotto"]["prezzo_indicativo"] == 6.9


def test_cancella_il_test(client: TestClient) -> None:
    creato = _crea(client)

    assert client.delete(f"/test/{creato['id']}").status_code == 204
    assert client.get(f"/test/{creato['id']}").status_code == 404


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("GET", "/test/{id}"),
        ("DELETE", "/test/{id}"),
        ("PUT", "/test/{id}/prodotto"),
    ],
)
@pytest.mark.parametrize("test_id", [str(uuid.uuid4()), "non-un-uuid"])
def test_test_inesistente_risponde_404(
    client: TestClient, method: str, path: str, test_id: str
) -> None:
    body = PRODOTTO if method == "PUT" else None

    response = client.request(method, path.format(id=test_id), json=body)

    assert response.status_code == 404
    assert response.json()["detail"] == "Test non trovato."


@pytest.mark.parametrize(
    "modifiche",
    [
        {"categoria": "elettronica"},
        {"prezzo_indicativo": 0},
        {"prezzo_indicativo": -3},
        {"nome": ""},
        {"nome": "x" * 121},
        {"descrizione": "x" * 2001},
        {"confezione": ""},
        {"canale_vendita": ""},
    ],
)
def test_scheda_non_valida_risponde_422(client: TestClient, modifiche: dict[str, Any]) -> None:
    assert client.post("/test", json={**PRODOTTO, **modifiche}).status_code == 422


@pytest.mark.parametrize("campo", ["nome", "categoria", "descrizione", "confezione"])
def test_campo_obbligatorio_mancante_risponde_422(client: TestClient, campo: str) -> None:
    dati = {k: v for k, v in PRODOTTO.items() if k != campo}

    assert client.post("/test", json=dati).status_code == 422


def test_il_database_rifiuta_una_categoria_non_ammessa(client: TestClient, engine: Engine) -> None:
    creato = _crea(client)

    with engine.connect() as connection, pytest.raises(IntegrityError):
        connection.execute(
            text("UPDATE prodotto SET categoria = 'elettronica' WHERE id = :id"),
            {"id": creato["prodotto"]["id"]},
        )


def test_migrazione_0002_converte_le_righe_esistenti(
    engine: Engine, alembic_config: Config
) -> None:
    command.downgrade(alembic_config, "0001")
    with engine.begin() as connection:
        test_id = connection.execute(
            text("INSERT INTO test (id, nome) VALUES (gen_random_uuid(), 'vecchio') RETURNING id")
        ).scalar_one()
        connection.execute(
            text(
                "INSERT INTO prodotto (id, test_id, nome, categoria, descrizione, confezione,"
                " prezzo_indicativo) VALUES (gen_random_uuid(), :t, 'Crema', "
                "'Food · creme spalmabili', 'Una crema', 'Vasetto', 6.90)"
            ),
            {"t": test_id},
        )

    command.upgrade(alembic_config, "head")

    with engine.begin() as connection:
        row = connection.execute(
            text("SELECT categoria, canale_vendita FROM prodotto WHERE test_id = :t"),
            {"t": test_id},
        ).one()
        connection.execute(text("DELETE FROM test WHERE id = :t"), {"t": test_id})
    assert tuple(row) == ("food", "non indicato")
