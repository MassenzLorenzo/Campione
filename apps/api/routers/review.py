from fastapi import APIRouter, status

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.review import Review, Scenario, ScenarioInput

router = APIRouter(tags=["7 · review"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.get("/test/{test_id}/review")
def leggi_review(test_id: str) -> Review:
    """Riepilogo del test e verdetto lancia / modifica / fermati."""
    raise not_implemented("S7-01 (#28)")


@router.post("/test/{test_id}/scenari", status_code=status.HTTP_201_CREATED)
def crea_scenario(test_id: str, scenario: ScenarioInput) -> Scenario:
    raise not_implemented("S7-02 (#29)")


@router.get("/test/{test_id}/scenari")
def confronta_scenari(test_id: str) -> list[Scenario]:
    """Fino a 3 scenari affiancati, compreso quello attuale."""
    raise not_implemented("S7-02 (#29)")
