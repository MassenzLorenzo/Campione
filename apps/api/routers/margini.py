from fastapi import APIRouter

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.margini import CostiInput, RisultatoMargini

router = APIRouter(tags=["5 · margini"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.put("/test/{test_id}/margini")
def calcola_margini(test_id: str, costi: CostiInput) -> RisultatoMargini:
    raise not_implemented("S5-01 (#25)")
