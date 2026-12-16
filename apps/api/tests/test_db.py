import uuid
from collections.abc import Iterator

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import Engine, delete, func, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from db.models import Prodotto, Risultato, RunSimulazione, Target, Test
from db.seed import TARGET_DEMO, seed_demo
from motore.profili import Target as Filtro
from motore.target import riepiloga

TABELLE = {
    "test",
    "prodotto",
    "target",
    "run_simulazione",
    "risposta_simulata",
    "risultato",
    "scenario",
}


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    with Session(engine) as session:
        yield session
        session.rollback()
        session.execute(delete(Test))  # cascades to every other table
        session.commit()


def _tables(engine: Engine) -> set[str]:
    return set(inspect(engine).get_table_names()) - {"alembic_version"}


def test_upgrade_creates_all_tables(engine: Engine) -> None:
    assert _tables(engine) == TABELLE


def test_models_match_migrations(engine: Engine, alembic_config: Config) -> None:
    # Fails if someone changes a model without writing a migration.
    command.check(alembic_config)


def test_downgrade_removes_tables_and_upgrade_restores_them(
    engine: Engine, alembic_config: Config
) -> None:
    command.downgrade(alembic_config, "base")
    assert _tables(engine) == set()

    command.upgrade(alembic_config, "head")
    assert _tables(engine) == TABELLE


def test_seed_creates_demo_once(session: Session) -> None:
    first = seed_demo(session)
    second = seed_demo(session)

    assert first.id == second.id
    assert session.scalar(select(func.count()).select_from(Test)) == 1
    assert session.scalar(select(Prodotto.nome).where(Prodotto.test_id == first.id))
    target = session.scalars(select(Target).where(Target.test_id == first.id)).one()
    filtro = Filtro(fasce_eta=frozenset(TARGET_DEMO.fasce_eta))
    assert target.filtri == TARGET_DEMO.model_dump()
    assert target.n_profili == riepiloga(filtro).n_profili


def test_step_corrente_must_be_between_1_and_8(session: Session) -> None:
    session.add(Test(nome="Fuori dal percorso", step_corrente=9))

    with pytest.raises(IntegrityError):
        session.flush()


def _run(session: Session) -> RunSimulazione:
    test = Test(nome="Run di prova")
    session.add(test)
    session.flush()
    run = RunSimulazione(
        test_id=test.id, tipo="compreresti", seed=42, modello="finto", versione_prompt="v0"
    )
    session.add(run)
    session.flush()
    return run


def _risultato(run_id: uuid.UUID, quota: float, basso: float, alto: float) -> Risultato:
    return Risultato(
        run_id=run_id,
        segmento="totale",
        classe="si",
        quota=quota,
        intervallo_basso=basso,
        intervallo_alto=alto,
        affidabilita=0.5,
        n_risposte=100,
    )


def test_risultato_accepts_quota_inside_interval(session: Session) -> None:
    run = _run(session)
    session.add(_risultato(run.id, quota=0.4, basso=0.3, alto=0.5))

    session.flush()


def test_risultato_rejects_quota_outside_interval(session: Session) -> None:
    run = _run(session)
    session.add(_risultato(run.id, quota=0.6, basso=0.3, alto=0.5))

    with pytest.raises(IntegrityError):
        session.flush()


def test_risultato_is_unique_per_segment_price_and_class(session: Session) -> None:
    # prezzo is NULL for "Lo compreresti?": two NULLs must still count as a duplicate.
    run = _run(session)
    session.add(_risultato(run.id, quota=0.4, basso=0.3, alto=0.5))
    session.flush()
    session.add(_risultato(run.id, quota=0.4, basso=0.3, alto=0.5))

    with pytest.raises(IntegrityError):
        session.flush()


def test_run_rejects_unknown_tipo(session: Session) -> None:
    test = Test(nome="Tipo sconosciuto")
    session.add(test)
    session.flush()
    session.add(
        RunSimulazione(test_id=test.id, tipo="altro", seed=1, modello="finto", versione_prompt="v0")
    )

    with pytest.raises(IntegrityError):
        session.flush()
