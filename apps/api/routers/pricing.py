from fastapi import APIRouter, status

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.comuni import RunSimulazione
from schemas.pricing import RisultatoPricing

router = APIRouter(tags=["3 · pricing"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.post("/test/{test_id}/pricing", status_code=status.HTTP_202_ACCEPTED)
def lancia_pricing(test_id: str) -> RunSimulazione:
    raise not_implemented("S3-01 (#22)")


@router.get("/test/{test_id}/pricing")
def risultato_pricing(test_id: str) -> RisultatoPricing:
    raise not_implemented("S3-01 (#22)")
