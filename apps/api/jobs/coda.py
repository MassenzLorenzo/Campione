"""Operazioni sulla coda: creare, prendere, aggiornare e chiudere una run.

Ogni cambio di una run in corso è condizionato a `stato = 'in_corso'`: se nel frattempo
la run è stata chiusa (per esempio segnata come interrotta da un riavvio), l'esecuzione
se ne accorge e si ferma senza sovrascriverla.
"""

import uuid
from decimal import Decimal
from typing import Any, cast

from sqlalchemy import CursorResult, Update, select, update
from sqlalchemy.orm import Session

from db.models import RunSimulazione

MESSAGGIO_INTERROTTA = (
    "La simulazione si è interrotta perché il server è ripartito. Lanciala di nuovo."
)


def crea_run(
    session: Session,
    *,
    test_id: uuid.UUID,
    tipo: str,
    seed: int,
    modello: str,
    versione_prompt: str,
) -> RunSimulazione:
    """Mette una run in coda. Il chiamante fa il commit e risponde subito (regola 3)."""
    run = RunSimulazione(
        test_id=test_id,
        tipo=tipo,
        seed=seed,
        modello=modello,
        versione_prompt=versione_prompt,
        stato="in_coda",
        avanzamento=0.0,
        profili_falliti=0,
        costo_eur=Decimal(0),
    )
    session.add(run)
    session.flush()
    return run


def prendi_prossima(session: Session) -> uuid.UUID | None:
    """La run in coda più vecchia, segnata come in corso. Due worker non prendono la stessa."""
    run_id = session.scalar(
        select(RunSimulazione.id)
        .where(RunSimulazione.stato == "in_coda")
        .order_by(RunSimulazione.created_at, RunSimulazione.id)
        .limit(1)
        .with_for_update(skip_locked=True)
    )
    if run_id is None:
        session.rollback()
        return None
    session.execute(
        update(RunSimulazione)
        .where(RunSimulazione.id == run_id)
        .values(stato="in_corso", avanzamento=0.0, profili_falliti=0, errore=None)
    )
    session.commit()
    return run_id


def _righe_cambiate(session: Session, istruzione: Update) -> int:
    return cast(CursorResult[Any], session.execute(istruzione)).rowcount


def _aggiorna_in_corso(session: Session, run_id: uuid.UUID, **valori: object) -> bool:
    istruzione = (
        update(RunSimulazione)
        .where(RunSimulazione.id == run_id, RunSimulazione.stato == "in_corso")
        .values(**valori)
    )
    return _righe_cambiate(session, istruzione) > 0


def segna_avanzamento(
    session: Session, run_id: uuid.UUID, avanzamento: float, profili_falliti: int
) -> bool:
    """Salva l'avanzamento. Falso se la run non è più in corso: chi esegue deve fermarsi."""
    ancora = _aggiorna_in_corso(
        session, run_id, avanzamento=avanzamento, profili_falliti=profili_falliti
    )
    session.commit()
    return ancora


def segna_completata(session: Session, run_id: uuid.UUID, profili_falliti: int) -> bool:
    """Chiude la run come completata, senza fare il commit: va insieme ai risultati."""
    return _aggiorna_in_corso(
        session, run_id, stato="completata", avanzamento=100.0, profili_falliti=profili_falliti
    )


def segna_fallita(session: Session, run_id: uuid.UUID, messaggio: str) -> bool:
    ancora = _aggiorna_in_corso(session, run_id, stato="fallita", errore=messaggio)
    session.commit()
    return ancora


def segna_interrotte(session: Session) -> int:
    """Al riavvio: le run rimaste in corso non le sta eseguendo più nessuno."""
    interrotte = _righe_cambiate(
        session,
        update(RunSimulazione)
        .where(RunSimulazione.stato == "in_corso")
        .values(stato="fallita", errore=MESSAGGIO_INTERROTTA),
    )
    session.commit()
    return interrotte
