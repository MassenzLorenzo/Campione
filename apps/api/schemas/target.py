"""Step 2 · Scegli il target (scheda B2).

I valori ammessi sono quelli del panel Istat di DAT-01 (motore/profili.py): fasce d'età
da 18 a 79 anni, sesso F/M, le 5 ripartizioni geografiche Istat e i quinti di reddito
familiare da 1 (più basso) a 5 (più alto). Una lista vuota vuol dire "tutti".
"""

from typing import Annotated

from pydantic import BaseModel, Field

from motore.profili import FasciaEta, Ripartizione, Sesso

QuintoReddito = Annotated[int, Field(ge=1, le=5)]


class TargetInput(BaseModel):
    fasce_eta: list[FasciaEta] = []
    sessi: list[Sesso] = []
    ripartizioni: list[Ripartizione] = []
    quinti_reddito: list[QuintoReddito] = []


class Conteggio(BaseModel):
    etichetta: str
    profili: int = Field(ge=0)


class Target(TargetInput):
    profili_totali: int = Field(ge=1, description="Clienti simulati del test, sempre gli stessi")
    per_eta: list[Conteggio]
    per_area: list[Conteggio]
    persone: int = Field(ge=0, description="Italiani di 18-79 anni nel target (Istat)")
    quota_italiani: float = Field(
        ge=0,
        le=100,
        description="Percentuale degli italiani di 18-79 anni nel target. Dato Istat, "
        "non una stima dei clienti simulati: non ha intervallo né affidabilità",
    )
