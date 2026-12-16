from fastapi import APIRouter, status

from routers.stub import NOT_IMPLEMENTED_RESPONSE, not_implemented
from schemas.prodotto import PrezzoSceltoInput, Prodotto, ProdottoInput, Test

router = APIRouter(tags=["1 · prodotto"], responses=NOT_IMPLEMENTED_RESPONSE)


@router.post("/test", status_code=status.HTTP_201_CREATED)
def crea_test(prodotto: ProdottoInput) -> Test:
    """Crea un test a partire dalla scheda prodotto dello step 1."""
    raise not_implemented("S1-01 (#13)")


@router.get("/test/{test_id}")
def leggi_test(test_id: str) -> Test:
    raise not_implemented("S1-01 (#13)")


@router.put("/test/{test_id}/prodotto")
def modifica_prodotto(test_id: str, prodotto: ProdottoInput) -> Prodotto:
    raise not_implemented("S1-01 (#13)")


@router.put("/test/{test_id}/prezzo")
def scegli_prezzo(test_id: str, prezzo: PrezzoSceltoInput) -> Test:
    """Salva il prezzo scelto allo step 3: è l'input degli step 4 e 5."""
    raise not_implemented("S3-01 (#22)")
