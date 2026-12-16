from fastapi import APIRouter
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import models
from motore.profili import FasciaEta, Ripartizione
from motore.profili import Target as FiltroProfili
from motore.target import RiepilogoTarget, riepiloga
from routers.prodotto import NOT_FOUND_RESPONSE, SessionDep, get_test_or_404
from schemas.target import Conteggio, Target, TargetInput

router = APIRouter(tags=["2 · target"], responses=NOT_FOUND_RESPONSE)

ETICHETTE_AREA: dict[Ripartizione, str] = {
    "nord-ovest": "Nord-ovest",
    "nord-est": "Nord-est",
    "centro": "Centro",
    "sud": "Sud",
    "isole": "Isole",
}


def _etichetta_eta(fascia: FasciaEta) -> str:
    return fascia.replace("-", "–") + " anni"


def _filtro(target: TargetInput) -> FiltroProfili:
    """Liste vuote = nessun filtro su quella variabile."""
    return FiltroProfili(
        fasce_eta=frozenset(target.fasce_eta) or None,
        sessi=frozenset(target.sessi) or None,
        ripartizioni=frozenset(target.ripartizioni) or None,
        quinti_reddito=frozenset(target.quinti_reddito) or None,
    )


def _to_target(target: TargetInput, riepilogo: RiepilogoTarget) -> Target:
    return Target(
        **target.model_dump(),
        profili_totali=riepilogo.n_profili,
        per_eta=[
            Conteggio(etichetta=_etichetta_eta(f), profili=n) for f, n in riepilogo.per_eta.items()
        ],
        per_area=[
            Conteggio(etichetta=ETICHETTE_AREA[r], profili=n)
            for r, n in riepilogo.per_ripartizione.items()
        ],
        persone=riepilogo.persone,
        quota_italiani=round(riepilogo.quota_italiani, 1),
    )


def _get_row(session: Session, test: models.Test) -> models.Target | None:
    return session.scalars(
        select(models.Target).where(models.Target.test_id == test.id)
    ).one_or_none()


@router.put("/test/{test_id}/target")
def imposta_target(test_id: str, target: TargetInput, session: SessionDep) -> Target:
    """Salva il target e restituisce come si distribuiscono i 200 clienti simulati."""
    test = get_test_or_404(session, test_id)
    riepilogo = riepiloga(_filtro(target))
    row = _get_row(session, test) or models.Target(test_id=test.id)
    row.filtri = target.model_dump()
    row.n_profili = riepilogo.n_profili
    session.add(row)
    session.commit()
    return _to_target(target, riepilogo)


@router.get("/test/{test_id}/target")
def leggi_target(test_id: str, session: SessionDep) -> Target:
    """Il target salvato. Se non è ancora stato scelto, il panel di tutta Italia."""
    test = get_test_or_404(session, test_id)
    row = _get_row(session, test)
    target = TargetInput.model_validate(row.filtri) if row else TargetInput()
    return _to_target(target, riepiloga(_filtro(target)))
