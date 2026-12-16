"""Esegue una run già presa dalla coda (stato in_corso). Gira in un thread del worker."""

import logging
import math
import threading
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.orm import Session, sessionmaker

from db.models import RunSimulazione
from jobs import coda
from jobs.esecutore import Esecutore, Esecutori

logger = logging.getLogger(__name__)

QUOTA_MINIMA_RIUSCITI = 0.5
"""Sotto metà dei profili riusciti la run fallisce: il panel non rispecchierebbe il target."""

MESSAGGIO_NON_DISPONIBILE = "Questo tipo di simulazione non è ancora disponibile."
MESSAGGIO_ERRORE = "La simulazione non è riuscita per un errore nostro. Riprova tra poco."
MESSAGGIO_TROPPI_FALLITI = (
    "Troppi clienti simulati non hanno risposto ({falliti} su {totale}). Riprova tra poco."
)


def esegui_run(
    session_factory: sessionmaker[Session],
    run_id: uuid.UUID,
    esecutori: Esecutori,
    stop: threading.Event | None = None,
) -> None:
    """Esegue la run fino a completata o fallita. Non lancia mai: gli errori finiscono nella run."""
    with session_factory() as session:
        run = session.get(RunSimulazione, run_id)
        if run is None:
            return
        esecutore = esecutori.get(run.tipo)
        if esecutore is None:
            coda.segna_fallita(session, run_id, MESSAGGIO_NON_DISPONIBILE)
            return
        try:
            _esegui(session, run, esecutore, stop or threading.Event())
        except Exception:
            logger.exception("Run %s fallita", run_id)
            session.rollback()
            coda.segna_fallita(session, run_id, MESSAGGIO_ERRORE)


def _esegui(
    session: Session,
    run: RunSimulazione,
    esecutore: Esecutore[Any, Any],
    stop: threading.Event,
) -> None:
    run_id = run.id
    lavori = esecutore.prepara(session, run)
    session.rollback()  # chiude la lettura: durante i lavori non teniamo transazioni aperte
    risultati: list[Any] = []
    falliti = 0
    for fatti, lavoro in enumerate(lavori, start=1):
        if stop.is_set():
            coda.segna_fallita(session, run_id, coda.MESSAGGIO_INTERROTTA)
            return
        try:
            risultati.append(esecutore.esegui(lavoro))
        except Exception:
            falliti += 1
            logger.warning("Run %s: lavoro %d saltato", run_id, fatti, exc_info=True)
        if not coda.segna_avanzamento(session, run_id, _avanzamento(fatti, lavori), falliti):
            logger.info("Run %s chiusa da fuori mentre girava: mi fermo", run_id)
            return
    if not _abbastanza_riusciti(len(risultati), len(lavori)):
        messaggio = MESSAGGIO_TROPPI_FALLITI.format(falliti=falliti, totale=len(lavori))
        coda.segna_fallita(session, run_id, messaggio)
        return
    esecutore.concludi(session, run, risultati)
    if coda.segna_completata(session, run_id, falliti):
        session.commit()
    else:
        session.rollback()


def _avanzamento(fatti: int, lavori: Sequence[object]) -> float:
    """Fino a 99: il 100 arriva solo quando i risultati sono salvati."""
    return min(99.0, math.floor(100 * fatti / len(lavori)))


def _abbastanza_riusciti(riusciti: int, totale: int) -> bool:
    return totale > 0 and riusciti >= QUOTA_MINIMA_RIUSCITI * totale
