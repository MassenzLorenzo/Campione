"""Step 1 · Descrivi il prodotto (scheda B1) e il test che lo contiene."""

from typing import Literal

from pydantic import BaseModel, Field

Categoria = Literal["food", "beauty", "altro"]


class ProdottoInput(BaseModel):
    nome: str = Field(min_length=1, max_length=120)
    categoria: Categoria
    descrizione: str = Field(min_length=1, max_length=2000)
    confezione: str = Field(min_length=1, max_length=300)
    prezzo_indicativo: float = Field(gt=0, description="Euro, IVA inclusa")
    canale_vendita: str = Field(min_length=1, max_length=120)
    immagine_url: str | None = None


class Prodotto(ProdottoInput):
    id: str


class Test(BaseModel):
    """Un percorso 1–8 di un utente."""

    id: str
    step_corrente: int = Field(ge=1, le=8)
    prezzo_scelto: float | None = Field(default=None, gt=0)
    prodotto: Prodotto


class PrezzoSceltoInput(BaseModel):
    prezzo: float = Field(gt=0, description="Euro, IVA inclusa")
