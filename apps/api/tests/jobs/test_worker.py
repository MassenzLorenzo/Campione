"""Il worker: run in parallelo, riavvio e arresto. Gira con asyncio.run, senza plugin."""

import asyncio
import threading
import time
import uuid
from collections.abc import Callable

from sqlalchemy import update
from sqlalchemy.orm import Session, sessionmaker

from db.models import RunSimulazione
from jobs import coda
from jobs.worker import Worker
from tests.jobs.conftest import EsecutoreFinto, leggi_run

NuovaRun = Callable[..., uuid.UUID]
TIMEOUT_S = 15.0


async def _aspetta(condizione: Callable[[], bool]) -> None:
    limite = time.monotonic() + TIMEOUT_S
    while not await asyncio.to_thread(condizione):
        assert time.monotonic() < limite, "il worker non ha finito in tempo"
        await asyncio.sleep(0.05)


def _stati(factory: sessionmaker[Session], *run_ids: uuid.UUID) -> list[str]:
    return [leggi_run(factory, r).stato for r in run_ids]


def test_due_run_in_parallelo_finiscono_entrambe(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    # La barriera si apre solo se le due run sono nel primo profilo nello stesso momento.
    esecutore = EsecutoreFinto(lavori=5, barriera=threading.Barrier(2))
    prima, seconda = nuova_run(), nuova_run()

    async def scenario() -> None:
        worker = Worker(factory, {"compreresti": esecutore}, concorrenza=2, intervallo_s=0.05)
        await worker.avvia()
        await _aspetta(lambda: _stati(factory, prima, seconda) == ["completata"] * 2)
        await worker.ferma()

    asyncio.run(scenario())

    assert not esecutore.barriera_rotta
    assert esecutore.conclusi == [[0, 2, 4, 6, 8]] * 2


def test_al_riavvio_segna_le_interrotte_e_riprende_la_coda(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    interrotta, in_coda = nuova_run(), nuova_run()
    with factory() as session:
        session.execute(
            update(RunSimulazione).where(RunSimulazione.id == interrotta).values(stato="in_corso")
        )
        session.commit()

    async def scenario() -> None:
        worker = Worker(factory, {"compreresti": EsecutoreFinto()}, intervallo_s=0.05)
        await worker.avvia()
        await _aspetta(lambda: _stati(factory, in_coda) == ["completata"])
        await worker.ferma()

    asyncio.run(scenario())

    assert leggi_run(factory, interrotta).stato == "fallita"
    assert leggi_run(factory, interrotta).errore == coda.MESSAGGIO_INTERROTTA


def test_fermando_il_worker_la_run_in_corso_risulta_interrotta(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    run_id = nuova_run()
    esecutore = EsecutoreFinto(lavori=200, attesa_s=0.02)

    async def scenario() -> None:
        worker = Worker(factory, {"compreresti": esecutore}, intervallo_s=0.05)
        await worker.avvia()
        await _aspetta(lambda: leggi_run(factory, run_id).avanzamento > 0)
        await worker.ferma()

    asyncio.run(scenario())

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == coda.MESSAGGIO_INTERROTTA
    assert esecutore.conclusi == []
