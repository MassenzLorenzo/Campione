import uuid
from typing import cast

from fastapi import APIRouter, HTTPException, status

from db.models import RunSimulazione as RunRow
from routers.prodotto import SessionDep
from schemas.comuni import RunSimulazione, StatoRun, TipoRun

NON_TROVATA = "Simulazione non trovata."

router = APIRouter(
    tags=["run"],
    responses={status.HTTP_404_NOT_FOUND: {"description": NON_TROVATA}},
)


def _run_or_404(session: SessionDep, run_id: str) -> RunRow:
    try:
        chiave = uuid.UUID(run_id)
    except ValueError:
        raise HTTPException(status.HTTP_404_NOT_FOUND, NON_TROVATA) from None
    run = session.get(RunRow, chiave)
    if run is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, NON_TROVATA)
    return run


def _to_schema(run: RunRow) -> RunSimulazione:
    return RunSimulazione(
        id=str(run.id),
        # il database accetta solo questi valori (vincoli CHECK su tipo e stato)
        tipo=cast(TipoRun, run.tipo),
        stato=cast(StatoRun, run.stato),
        avanzamento=run.avanzamento,
        errore=run.errore,
        seed=run.seed,
        modello=run.modello,
        versione_prompt=run.versione_prompt,
        costo_eur=float(run.costo_eur),
    )


@router.get("/run/{run_id}")
def stato_run(run_id: str, session: SessionDep) -> RunSimulazione:
    """Stato e avanzamento di una simulazione. Il frontend lo chiede ogni 2 secondi."""
    return _to_schema(_run_or_404(session, run_id))
