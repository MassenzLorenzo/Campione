"""Step 5 · Preview margini (scheda D6): quanto ci guadagni?

Margini e pareggio sono calcoli sui costi dati dall'utente: hanno un intervallo
(dall'incertezza sul costo) ma non un'affidabilità. I volumi vengono dai clienti
simulati, quindi ce l'hanno.
"""

from typing import Literal

from pydantic import BaseModel, Field

from schemas.comuni import Affidabilita, Intervallo, ValoreConIntervallo

NomeScenarioVolume = Literal["prudente", "base", "ottimista"]


class CostiInput(BaseModel):
    costo_unitario: float = Field(gt=0, description="Euro per pezzo")
    costo_unitario_intervallo: Intervallo | None = Field(
        default=None, description="Se il costo è incerto: da quanto a quanto, in euro"
    )
    iva_percento: float = Field(ge=0, le=100)
    commissioni_percento: float = Field(ge=0, le=100)
    spedizione: float = Field(ge=0, description="Euro per pezzo")
    costi_lancio: float = Field(ge=0, description="Costi fissi di lancio, in euro")


class ScenarioVolume(BaseModel):
    nome: NomeScenarioVolume
    pezzi: ValoreConIntervallo
    guadagno: ValoreConIntervallo
    affidabilita: Affidabilita


class RisultatoMargini(BaseModel):
    prezzo: float
    costi: CostiInput
    margine_per_pezzo: ValoreConIntervallo
    margine_percento: ValoreConIntervallo
    pareggio_pezzi: ValoreConIntervallo
    scenari_volume: list[ScenarioVolume] = Field(min_length=3, max_length=3)
