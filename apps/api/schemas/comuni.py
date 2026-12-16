"""Tipi usati da più step: intervalli, affidabilità, percentuali e run."""

from typing import Literal, Self

from pydantic import BaseModel, Field, model_validator

from motore.affidabilita import LivelloAffidabilita

StatoRun = Literal["in_coda", "in_corso", "completata", "fallita"]  # come nel database (INF-03)
TipoRun = Literal["compreresti", "prezzo"]


class Intervallo(BaseModel):
    """Margine d'errore di una stima: il valore vero sta probabilmente tra min e max."""

    min: float
    max: float

    @model_validator(mode="after")
    def _min_non_supera_max(self) -> Self:
        if self.min > self.max:
            raise ValueError("min non può essere maggiore di max")
        return self


class Affidabilita(BaseModel):
    """Quanto fidarsi di una stima. La regola è nell'ADR 0006 (motore/affidabilita.py)."""

    livello: LivelloAffidabilita
    punteggio: float | None = Field(default=None, ge=0, le=10)


class ValoreConIntervallo(BaseModel):
    """Un numero (euro, pezzi) con il suo margine d'errore."""

    valore: float
    intervallo: Intervallo

    @model_validator(mode="after")
    def _valore_dentro_intervallo(self) -> Self:
        if not self.intervallo.min <= self.valore <= self.intervallo.max:
            raise ValueError("il valore deve stare dentro l'intervallo")
        return self


class Percentuale(ValoreConIntervallo):
    """Percentuale da 0 a 100 stimata dai clienti simulati.

    Regola 5 di CLAUDE.md: non esiste una percentuale senza intervallo e affidabilità.
    """

    valore: float = Field(ge=0, le=100)
    affidabilita: Affidabilita

    @model_validator(mode="after")
    def _intervallo_tra_0_e_100(self) -> Self:
        if self.intervallo.min < 0 or self.intervallo.max > 100:
            raise ValueError("l'intervallo di una percentuale sta tra 0 e 100")
        return self


class RunSimulazione(BaseModel):
    """Una simulazione in background (MOT-03). Il frontend ne chiede lo stato ogni 2 secondi."""

    id: str
    tipo: TipoRun
    stato: StatoRun
    avanzamento: float = Field(ge=0, le=100, description="Percentuale di completamento")
    errore: str | None = None
    seed: int
    modello: str
    versione_prompt: str
    costo_eur: float | None = Field(default=None, ge=0)
