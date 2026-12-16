from fastapi import APIRouter

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.target import Target, TargetInput

router = APIRouter(tags=["2 · target"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.put("/test/{test_id}/target")
def imposta_target(test_id: str, target: TargetInput) -> Target:
    """Salva il target e restituisce quanti profili ci sono e come sono distribuiti."""
    raise not_implemented("S2-01 (#15)")
