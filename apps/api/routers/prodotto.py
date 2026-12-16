import uuid
from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import models
from db.session import get_session
from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.prodotto import PrezzoSceltoInput, Prodotto, ProdottoInput, Test

router = APIRouter(tags=["1 · prodotto"])

SessionDep = Annotated[Session, Depends(get_session)]
NOT_FOUND_RESPONSE: dict[int | str, dict[str, str]] = {
    status.HTTP_404_NOT_FOUND: {"description": "Test non trovato"}
}
CENT = Decimal("0.01")


def _money(value: float) -> Decimal:
    """Euro con due decimali, come nella colonna del database."""
    return Decimal(str(value)).quantize(CENT)


def _not_found() -> HTTPException:
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Test non trovato.")


def get_test_or_404(session: Session, test_id: str) -> models.Test:
    try:
        key = uuid.UUID(test_id)
    except ValueError:
        raise _not_found() from None
    test = session.get(models.Test, key)
    if test is None:
        raise _not_found()
    return test


def _get_prodotto(session: Session, test: models.Test) -> models.Prodotto:
    prodotto = session.scalars(
        select(models.Prodotto).where(models.Prodotto.test_id == test.id)
    ).one_or_none()
    if prodotto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scheda prodotto non trovata."
        )
    return prodotto


def _write_prodotto(row: models.Prodotto, data: ProdottoInput) -> None:
    row.nome = data.nome
    row.categoria = data.categoria
    row.descrizione = data.descrizione
    row.confezione = data.confezione
    row.prezzo_indicativo = _money(data.prezzo_indicativo)
    row.canale_vendita = data.canale_vendita
    row.immagine_url = data.immagine_url


def _to_prodotto(row: models.Prodotto) -> Prodotto:
    return Prodotto.model_validate(
        {
            "id": str(row.id),
            "nome": row.nome,
            "categoria": row.categoria,
            "descrizione": row.descrizione,
            "confezione": row.confezione,
            "prezzo_indicativo": float(row.prezzo_indicativo),
            "canale_vendita": row.canale_vendita,
            "immagine_url": row.immagine_url,
        }
    )


def _to_test(test: models.Test, prodotto: models.Prodotto) -> Test:
    prezzo = test.prezzo_scelto
    return Test(
        id=str(test.id),
        step_corrente=test.step_corrente,
        prezzo_scelto=float(prezzo) if prezzo is not None else None,
        prodotto=_to_prodotto(prodotto),
    )


@router.post("/test", status_code=status.HTTP_201_CREATED)
def crea_test(prodotto: ProdottoInput, session: SessionDep) -> Test:
    """Crea un test a partire dalla scheda prodotto dello step 1."""
    test = models.Test(nome=prodotto.nome, step_corrente=1)
    session.add(test)
    session.flush()
    row = models.Prodotto(test_id=test.id)
    _write_prodotto(row, prodotto)
    session.add(row)
    session.commit()
    return _to_test(test, row)


@router.get("/test/{test_id}", responses=NOT_FOUND_RESPONSE)
def leggi_test(test_id: str, session: SessionDep) -> Test:
    test = get_test_or_404(session, test_id)
    return _to_test(test, _get_prodotto(session, test))


@router.delete(
    "/test/{test_id}", status_code=status.HTTP_204_NO_CONTENT, responses=NOT_FOUND_RESPONSE
)
def cancella_test(test_id: str, session: SessionDep) -> Response:
    """Cancella il test e tutto quello che contiene (prodotto, target, run, scenari)."""
    session.delete(get_test_or_404(session, test_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/test/{test_id}/prodotto", responses=NOT_FOUND_RESPONSE)
def modifica_prodotto(test_id: str, prodotto: ProdottoInput, session: SessionDep) -> Prodotto:
    test = get_test_or_404(session, test_id)
    row = _get_prodotto(session, test)
    _write_prodotto(row, prodotto)
    test.nome = prodotto.nome
    session.commit()
    return _to_prodotto(row)


@router.put("/test/{test_id}/prezzo", responses=NOT_IMPLEMENTED_RESPONSE)
def scegli_prezzo(test_id: str, prezzo: PrezzoSceltoInput) -> Test:
    """Salva il prezzo scelto allo step 3: è l'input degli step 4 e 5."""
    raise not_implemented("S3-01 (#22)")
