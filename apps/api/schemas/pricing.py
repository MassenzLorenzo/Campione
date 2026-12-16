"""Step 3 · Pricing (scheda C5): intenzione d'acquisto a più prezzi."""

from pydantic import BaseModel

from motore.profili import FasciaEta
from schemas.comuni import Affidabilita, Percentuale, RunSimulazione


class PuntoCurva(BaseModel):
    prezzo: float
    si: Percentuale


class FasciaPrezzo(BaseModel):
    da: float
    a: float


class PrezzoPerEta(BaseModel):
    fascia_eta: FasciaEta
    prezzo_consigliato: float


class RisultatoPricing(BaseModel):
    run: RunSimulazione
    curva: list[PuntoCurva]
    fascia_consigliata: FasciaPrezzo
    per_eta: list[PrezzoPerEta]
    affidabilita: Affidabilita
