from fastapi import APIRouter, status

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.compreresti import RisultatoCompreresti
from schemas.comuni import RunSimulazione

router = APIRouter(tags=["4 · compreresti"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.post("/test/{test_id}/compreresti", status_code=status.HTTP_202_ACCEPTED)
def lancia_compreresti(test_id: str) -> RunSimulazione:
    raise not_implemented("S4-01 (#18)")


@router.get("/test/{test_id}/compreresti")
def risultato_compreresti(test_id: str) -> RisultatoCompreresti:
    raise not_implemented("S4-01 (#18)")
