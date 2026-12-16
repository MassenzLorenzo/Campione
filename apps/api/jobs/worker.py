"""Worker nello stesso servizio dell'API: niente code esterne nel prototipo (MOT-03).

All'avvio segna come fallite le run rimaste in corso (le eseguiva il processo di prima),
poi `concorrenza` cicli prendono le run in coda e le eseguono in un thread ciascuno.
Presuppone una sola istanza dell'API, come nel deploy del prototipo (ADR 0001).
"""

import asyncio
import logging
import threading

from sqlalchemy.orm import Session, sessionmaker

from jobs import coda
from jobs.esecutore import Esecutori
from jobs.esecuzione import esegui_run

logger = logging.getLogger(__name__)


class Worker:
    def __init__(
        self,
        session_factory: sessionmaker[Session],
        esecutori: Esecutori,
        *,
        concorrenza: int = 2,
        intervallo_s: float = 1.0,
    ) -> None:
        self._session_factory = session_factory
        self._esecutori = esecutori
        self._concorrenza = concorrenza
        self._intervallo_s = intervallo_s
        self._stop = threading.Event()
        self._cicli: list[asyncio.Task[None]] = []

    async def avvia(self) -> None:
        try:
            interrotte = await asyncio.to_thread(self._segna_interrotte)
        except Exception:
            logger.exception("Non riesco a segnare le run interrotte: il database risponde?")
        else:
            if interrotte:
                logger.warning("%d run interrotte dal riavvio segnate come fallite", interrotte)
        self._cicli = [asyncio.create_task(self._ciclo()) for _ in range(self._concorrenza)]

    async def ferma(self) -> None:
        """Le run in corso si fermano al prossimo profilo e vengono segnate come interrotte."""
        self._stop.set()
        await asyncio.gather(*self._cicli)
        self._cicli = []

    def _segna_interrotte(self) -> int:
        with self._session_factory() as session:
            return coda.segna_interrotte(session)

    async def _ciclo(self) -> None:
        while not self._stop.is_set():
            try:
                lavorato = await asyncio.to_thread(self._prendi_ed_esegui)
            except Exception:
                logger.exception("Errore del worker, riprovo tra poco")
                lavorato = False
            if not lavorato:
                await asyncio.sleep(self._intervallo_s)

    def _prendi_ed_esegui(self) -> bool:
        """Esegue una run se ce n'è una in coda. Falso se la coda era vuota."""
        with self._session_factory() as session:
            run_id = coda.prendi_prossima(session)
        if run_id is None:
            return False
        esegui_run(self._session_factory, run_id, self._esecutori, self._stop)
        return True
