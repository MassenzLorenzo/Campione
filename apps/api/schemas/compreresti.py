"""Step 4 · Lo compreresti? (scheda C6). Mappatura 1–5 → sì/forse/no nell'ADR 0003."""

from typing import Literal

from pydantic import BaseModel, Field

from motore.affidabilita import Indice, Stima, StimaSiForseNo
from schemas.comuni import Affidabilita, Intervallo, Percentuale, RunSimulazione

Risposta = Literal["si", "forse", "no"]


class SiForseNo(BaseModel):
    si: Percentuale
    forse: Percentuale
    no: Percentuale


def percentuale_da_stima(stima: Stima, indice: Indice) -> Percentuale:
    return Percentuale(
        valore=stima.valore,
        intervallo=Intervallo(min=stima.min, max=stima.max),
        affidabilita=Affidabilita(livello=indice.livello, punteggio=indice.punteggio),
    )


def si_forse_no_da_motore(stima: StimaSiForseNo) -> SiForseNo:
    """Collega il motore (MOT-04) al contratto: le tre percentuali hanno lo stesso indice."""
    return SiForseNo(
        si=percentuale_da_stima(stima.si, stima.affidabilita),
        forse=percentuale_da_stima(stima.forse, stima.affidabilita),
        no=percentuale_da_stima(stima.no, stima.affidabilita),
    )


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
