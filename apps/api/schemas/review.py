"""Step 7 · Review e scenari (scheda B7)."""

from typing import Literal

from pydantic import BaseModel, Field

from schemas.comuni import Affidabilita, Percentuale, ValoreConIntervallo
from schemas.target import TargetInput

Verdetto = Literal["lancia", "modifica", "fermati"]


class Review(BaseModel):
    prezzo: float
    si: Percentuale
    margine_per_pezzo: ValoreConIntervallo
    pareggio_pezzi: ValoreConIntervallo
    affidabilita: Affidabilita
    verdetto: Verdetto
    motivo: str = Field(description="Una frase che spiega il verdetto")


class ScenarioInput(BaseModel):
    """Cosa cambia rispetto al test. I campi lasciati vuoti restano come nel test."""

    nome: str = Field(min_length=1, max_length=60)
    prezzo: float | None = Field(default=None, gt=0)
    target: TargetInput | None = None
    confezione: str | None = Field(default=None, min_length=1, max_length=300)


class Scenario(BaseModel):
    id: str
    nome: str
    descrizione: str
    prezzo: float
    si: Percentuale
    pareggio_pezzi: ValoreConIntervallo
    attuale: bool
