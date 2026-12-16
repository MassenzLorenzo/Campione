"""Step 4 · Lo compreresti? (scheda C6). Mappatura 1–5 → sì/forse/no nell'ADR 0003."""

from typing import Literal

from pydantic import BaseModel, Field

from schemas.comuni import Percentuale, RunSimulazione

Risposta = Literal["si", "forse", "no"]


class SiForseNo(BaseModel):
    si: Percentuale
    forse: Percentuale
    no: Percentuale


class RisultatoSegmento(SiForseNo):
    segmento: str


class Commento(BaseModel):
    risposta: Risposta
    profilo: str = Field(description="Descrizione breve, mai dati personali reali")
    testo: str


class RisultatoCompreresti(SiForseNo):
    run: RunSimulazione
    prezzo: float
    distribuzione: list[float] = Field(
        min_length=5, max_length=5, description="Probabilità dei livelli 1–5 (metodo SSR)"
    )
    per_segmento: list[RisultatoSegmento]
    commenti: list[Commento] = Field(max_length=5)
