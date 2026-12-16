"""Cosa deve saper fare il codice di un tipo di run (compreresti, prezzo) per girare nella coda.

L'esecuzione è divisa in tre parti, così la coda può saltare un profilo che fallisce
senza fermare tutta la run e aggiornare l'avanzamento dopo ogni profilo:

1. `prepara` legge dal database quello che serve (prodotto, target) e restituisce i lavori,
   di solito uno per cliente simulato e ripetizione;
2. `esegui` fa un lavoro, senza toccare il database (gira in un thread e può fallire);
3. `concludi` salva i risultati dei lavori riusciti e il costo nella stessa transazione
   che segna la run come completata.
"""

from collections.abc import Mapping, Sequence
from typing import Any, Protocol, TypeVar

from sqlalchemy.orm import Session

from db.models import RunSimulazione

L = TypeVar("L")
R = TypeVar("R")


class Esecutore(Protocol[L, R]):
    def prepara(self, session: Session, run: RunSimulazione) -> Sequence[L]: ...

    def esegui(self, lavoro: L) -> R: ...

    def concludi(self, session: Session, run: RunSimulazione, risultati: Sequence[R]) -> None: ...


# Ogni esecutore ha i suoi tipi di lavoro e risultato: per la coda sono opachi.
Esecutori = Mapping[str, Esecutore[Any, Any]]

ESECUTORI: dict[str, Esecutore[Any, Any]] = {}
"""Gli esecutori dei tipi di run. "compreresti" arriva con MOT-02/S4-01, "prezzo" con MOT-05/S3-01:
finché manca, una run di quel tipo fallisce con un messaggio chiaro."""
