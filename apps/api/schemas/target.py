"""Step 2 · Scegli il target (scheda B2).

Fasce d'età e di reddito sono provvisorie: le fissa DAT-01 (#8) con i dati Istat.
Le aree sono le 5 ripartizioni geografiche Istat. Una lista vuota vuol dire "tutti".
"""

from typing import Literal

from pydantic import BaseModel, Field

FasciaEta = Literal["18-29", "30-39", "40-59", "60+"]
Sesso = Literal["donne", "uomini"]
Area = Literal["nord_ovest", "nord_est", "centro", "sud", "isole"]
FasciaReddito = Literal["basso", "medio", "alto"]


class TargetInput(BaseModel):
    fasce_eta: list[FasciaEta] = []
    sesso: list[Sesso] = []
    aree: list[Area] = []
    fasce_reddito: list[FasciaReddito] = []


class Conteggio(BaseModel):
    etichetta: str
    profili: int = Field(ge=0)


class Target(TargetInput):
    profili_totali: int = Field(ge=0)
    per_eta: list[Conteggio]
    per_area: list[Conteggio]
    avviso: str | None = Field(
        default=None, description="Presente se il target ha meno di 50 profili"
    )
