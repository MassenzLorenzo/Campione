from fastapi import APIRouter

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.comuni import RunSimulazione

router = APIRouter(tags=["run"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.get("/run/{run_id}")
def stato_run(run_id: str) -> RunSimulazione:
    """Stato e avanzamento di una simulazione. Il frontend lo chiede ogni 2 secondi."""
    raise not_implemented("MOT-03 (#17)")
