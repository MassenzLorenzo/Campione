"""Esecuzione di una run: avanzamento, profili che falliscono, errori e interruzioni."""

import threading
import uuid
from collections.abc import Callable
from decimal import Decimal

from sqlalchemy import update
from sqlalchemy.orm import Session, sessionmaker

from db.models import RunSimulazione
from jobs import coda
from jobs.esecuzione import (
    MESSAGGIO_ERRORE,
    MESSAGGIO_NON_DISPONIBILE,
    esegui_run,
)
from tests.jobs.conftest import EsecutoreFinto, leggi_run

NuovaRun = Callable[..., uuid.UUID]


def _prendi(factory: sessionmaker[Session]) -> uuid.UUID:
    with factory() as session:
        run_id = coda.prendi_prossima(session)
    assert run_id is not None
    return run_id


def test_prende_la_run_piu_vecchia_una_volta_sola(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    prima = nuova_run()
    seconda = nuova_run()

    assert _prendi(factory) == prima
    assert _prendi(factory) == seconda
    with factory() as session:
        assert coda.prendi_prossima(session) is None
    assert leggi_run(factory, prima).stato == "in_corso"


def test_completa_la_run_e_salva_i_risultati(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    esecutore = EsecutoreFinto(lavori=4)
    run_id = nuova_run()

    esegui_run(factory, _prendi(factory), {"compreresti": esecutore})

    run = leggi_run(factory, run_id)
    assert run.stato == "completata"
    assert run.avanzamento == 100
    assert run.profili_falliti == 0
    assert run.costo_eur == Decimal("0.0123")
    assert esecutore.conclusi == [[0, 2, 4, 6]]


def test_salva_l_avanzamento_dopo_ogni_profilo(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    visti: dict[int, float] = {}
    run_id = nuova_run()

    def guarda(lavoro: int) -> None:
        visti[lavoro] = leggi_run(factory, run_id).avanzamento

    esegui_run(factory, _prendi(factory), {"compreresti": EsecutoreFinto(durante=guarda)})

    assert visti == {i: 10.0 * i for i in range(10)}


def test_un_profilo_che_fallisce_viene_saltato_e_contato(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    esecutore = EsecutoreFinto(lavori=10, falliscono=frozenset({3, 7}))
    run_id = nuova_run()

    esegui_run(factory, _prendi(factory), {"compreresti": esecutore})

    run = leggi_run(factory, run_id)
    assert run.stato == "completata"
    assert run.profili_falliti == 2
    assert esecutore.conclusi == [[0, 2, 4, 8, 10, 12, 16, 18]]


def test_fallisce_se_risponde_meno_di_meta_dei_profili(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    esecutore = EsecutoreFinto(lavori=10, falliscono=frozenset(range(6)))
    run_id = nuova_run()

    esegui_run(factory, _prendi(factory), {"compreresti": esecutore})

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == ("Troppi clienti simulati non hanno risposto (6 su 10). Riprova tra poco.")
    assert run.profili_falliti == 6
    assert esecutore.conclusi == []


def test_un_errore_prima_dei_profili_fa_fallire_la_run(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    run_id = nuova_run()

    esegui_run(factory, _prendi(factory), {"compreresti": EsecutoreFinto(errore_in_prepara=True)})

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == MESSAGGIO_ERRORE


def test_un_tipo_senza_esecutore_fallisce_con_un_messaggio_chiaro(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    run_id = nuova_run(tipo="prezzo")

    esegui_run(factory, _prendi(factory), {"compreresti": EsecutoreFinto()})

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == MESSAGGIO_NON_DISPONIBILE


def test_si_ferma_se_la_run_viene_chiusa_mentre_gira(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    run_id = nuova_run()

    def chiudi_da_fuori(lavoro: int) -> None:
        if lavoro == 3:
            with factory() as session:
                assert coda.segna_interrotte(session) == 1

    esecutore = EsecutoreFinto(durante=chiudi_da_fuori)
    esegui_run(factory, _prendi(factory), {"compreresti": esecutore})

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == coda.MESSAGGIO_INTERROTTA
    assert run.avanzamento == 30  # i lavori 0, 1 e 2: il 3 ha trovato la run già chiusa
    assert esecutore.conclusi == []


def test_con_lo_stop_la_run_viene_segnata_come_interrotta(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    stop = threading.Event()
    run_id = nuova_run()

    def ferma_al_quinto(lavoro: int) -> None:
        if lavoro == 4:
            stop.set()

    esegui_run(
        factory, _prendi(factory), {"compreresti": EsecutoreFinto(durante=ferma_al_quinto)}, stop
    )

    run = leggi_run(factory, run_id)
    assert run.stato == "fallita"
    assert run.errore == coda.MESSAGGIO_INTERROTTA


def test_al_riavvio_le_run_in_corso_diventano_fallite(
    factory: sessionmaker[Session], nuova_run: NuovaRun
) -> None:
    in_corso = nuova_run()
    in_coda = nuova_run()
    with factory() as session:
        session.execute(
            update(RunSimulazione).where(RunSimulazione.id == in_corso).values(stato="in_corso")
        )
        session.commit()
        assert coda.segna_interrotte(session) == 1

    assert leggi_run(factory, in_corso).stato == "fallita"
    assert leggi_run(factory, in_corso).errore == coda.MESSAGGIO_INTERROTTA
    assert leggi_run(factory, in_coda).stato == "in_coda"
