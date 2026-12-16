"""Fixture per i test della coda: database di prova, un test e un esecutore finto."""

import threading
import time
import uuid
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, field
from decimal import Decimal

import pytest
from sqlalchemy import Engine, delete
from sqlalchemy.orm import Session, sessionmaker

from db.models import RunSimulazione, Test
from jobs import coda


@pytest.fixture
def factory(engine: Engine) -> Iterator[sessionmaker[Session]]:
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    yield factory
    with factory() as session:
        session.execute(delete(Test))
        session.commit()


@pytest.fixture
def test_id(factory: sessionmaker[Session]) -> uuid.UUID:
    with factory() as session:
        test = Test(nome="Test della coda")
        session.add(test)
        session.commit()
        return test.id


@pytest.fixture
def nuova_run(factory: sessionmaker[Session], test_id: uuid.UUID) -> Callable[..., uuid.UUID]:
    def crea(tipo: str = "compreresti") -> uuid.UUID:
        with factory() as session:
            run = coda.crea_run(
                session,
                test_id=test_id,
                tipo=tipo,
                seed=42,
                modello="finto",
                versione_prompt="v0",
            )
            session.commit()
            return run.id

    return crea


def leggi_run(factory: sessionmaker[Session], run_id: uuid.UUID) -> RunSimulazione:
    with factory() as session:
        run = session.get(RunSimulazione, run_id)
        assert run is not None
        return run


@dataclass
class EsecutoreFinto:
    """Lavori numerati da 0: il risultato è il doppio, quelli in `falliscono` lanciano."""

    lavori: int = 10
    falliscono: frozenset[int] = frozenset()
    attesa_s: float = 0.0
    errore_in_prepara: bool = False
    barriera: threading.Barrier | None = None
    barriera_rotta: bool = False
    durante: Callable[[int], None] | None = None
    conclusi: list[list[int]] = field(default_factory=list)

    def prepara(self, session: Session, run: RunSimulazione) -> Sequence[int]:
        if self.errore_in_prepara:
            raise RuntimeError("prodotto mancante")
        return list(range(self.lavori))

    def esegui(self, lavoro: int) -> int:
        if self.barriera is not None and lavoro == 0:
            try:
                self.barriera.wait(timeout=10)
            except threading.BrokenBarrierError:
                self.barriera_rotta = True
        if self.durante is not None:
            self.durante(lavoro)
        time.sleep(self.attesa_s)
        if lavoro in self.falliscono:
            raise ValueError(f"il profilo {lavoro} non ha risposto")
        return 2 * lavoro

    def concludi(self, session: Session, run: RunSimulazione, risultati: Sequence[int]) -> None:
        self.conclusi.append(list(risultati))
        run.costo_eur = Decimal("0.0123")
