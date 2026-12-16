"""Tabelle del prototipo. I nomi seguono docs/architettura.md."""

import uuid
from decimal import Decimal
from typing import Any

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Float,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base, IdMixin, TimestampMixin

TIPI_RUN = ("compreresti", "prezzo")
STATI_RUN = ("in_coda", "in_corso", "completata", "fallita")
CLASSI = ("si", "forse", "no")
CATEGORIE = ("food", "beauty", "altro")

Money = Numeric(10, 2)


def _one_of(column: str, values: tuple[str, ...]) -> str:
    quoted = ", ".join(f"'{value}'" for value in values)
    return f"{column} IN ({quoted})"


def _test_fk(*, unique: bool = False) -> Mapped[uuid.UUID]:
    return mapped_column(ForeignKey("test.id", ondelete="CASCADE"), index=not unique, unique=unique)


class Test(IdMixin, TimestampMixin, Base):
    """Un percorso 1–8 di un utente."""

    __tablename__ = "test"
    __table_args__ = (CheckConstraint("step_corrente BETWEEN 1 AND 8", name="step_corrente"),)
    __test__ = False  # not a pytest test class, despite the name

    nome: Mapped[str] = mapped_column(String(200))
    step_corrente: Mapped[int] = mapped_column(Integer, default=1, server_default="1")
    prezzo_scelto: Mapped[Decimal | None] = mapped_column(Money)


class Prodotto(IdMixin, TimestampMixin, Base):
    """Scheda dello step 1. Una per test."""

    __tablename__ = "prodotto"
    __table_args__ = (
        CheckConstraint("prezzo_indicativo > 0", name="prezzo_indicativo_positivo"),
        CheckConstraint(_one_of("categoria", CATEGORIE), name="categoria"),
    )

    test_id: Mapped[uuid.UUID] = _test_fk(unique=True)
    nome: Mapped[str] = mapped_column(String(200))
    categoria: Mapped[str] = mapped_column(String(100))
    descrizione: Mapped[str] = mapped_column(Text)
    confezione: Mapped[str] = mapped_column(Text)
    prezzo_indicativo: Mapped[Decimal] = mapped_column(Money)
    canale_vendita: Mapped[str] = mapped_column(String(120))
    immagine_url: Mapped[str | None] = mapped_column(Text)


class Target(IdMixin, TimestampMixin, Base):
    """Segmenti dello step 2. La forma di `filtri` la fissa S2-01."""

    __tablename__ = "target"
    __table_args__ = (CheckConstraint("n_profili > 0", name="n_profili_positivo"),)

    test_id: Mapped[uuid.UUID] = _test_fk(unique=True)
    filtri: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict, server_default="{}")
    n_profili: Mapped[int] = mapped_column(Integer)


class RunSimulazione(IdMixin, TimestampMixin, Base):
    """Una simulazione: salva tutto quello che serve a ripeterla e quanto è costata."""

    __tablename__ = "run_simulazione"
    __table_args__ = (
        CheckConstraint(_one_of("tipo", TIPI_RUN), name="tipo"),
        CheckConstraint(_one_of("stato", STATI_RUN), name="stato"),
        CheckConstraint("costo_eur >= 0", name="costo_non_negativo"),
        CheckConstraint(
            "n_chiamate >= 0 AND token_input >= 0 AND token_output >= 0 AND costo_usd >= 0",
            name="uso_non_negativo",
        ),
    )

    test_id: Mapped[uuid.UUID] = _test_fk()
    tipo: Mapped[str] = mapped_column(String(20))
    stato: Mapped[str] = mapped_column(String(20), default="in_coda", server_default="in_coda")
    seed: Mapped[int] = mapped_column(BigInteger)
    modello: Mapped[str] = mapped_column(String(100))
    versione_prompt: Mapped[str] = mapped_column(String(50))
    costo_eur: Mapped[Decimal] = mapped_column(
        Numeric(10, 4), default=Decimal(0), server_default="0"
    )
    # Model usage from llm.RunLedger.totals() (MOT-01). Cost in dollars, as in the price list.
    n_chiamate: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    token_input: Mapped[int] = mapped_column(BigInteger, default=0, server_default="0")
    token_output: Mapped[int] = mapped_column(BigInteger, default=0, server_default="0")
    costo_usd: Mapped[Decimal] = mapped_column(
        Numeric(10, 4), default=Decimal(0), server_default="0"
    )
    errore: Mapped[str | None] = mapped_column(Text)


class RispostaSimulata(IdMixin, TimestampMixin, Base):
    """La risposta di un cliente simulato. Il profilo è sintetico, mai una persona vera."""

    __tablename__ = "risposta_simulata"
    __table_args__ = (CheckConstraint(_one_of("classe", CLASSI), name="classe"),)

    run_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("run_simulazione.id", ondelete="CASCADE"), index=True
    )
    profilo: Mapped[dict[str, Any]] = mapped_column(JSONB)
    segmento: Mapped[str] = mapped_column(String(100))
    prezzo: Mapped[Decimal | None] = mapped_column(Money)
    commento: Mapped[str] = mapped_column(Text)
    distribuzione: Mapped[list[float]] = mapped_column(JSONB)
    classe: Mapped[str] = mapped_column(String(10))


class Risultato(IdMixin, TimestampMixin, Base):
    """Aggregato per run, segmento, prezzo e classe. Ogni quota ha intervallo e affidabilità."""

    __tablename__ = "risultato"
    __table_args__ = (
        CheckConstraint(_one_of("classe", CLASSI), name="classe"),
        CheckConstraint(
            "0 <= intervallo_basso AND intervallo_basso <= quota "
            "AND quota <= intervallo_alto AND intervallo_alto <= 1",
            name="intervallo_contiene_quota",
        ),
        CheckConstraint("affidabilita BETWEEN 0 AND 1", name="affidabilita"),
        CheckConstraint("n_risposte > 0", name="n_risposte_positivo"),
        UniqueConstraint(
            "run_id",
            "segmento",
            "prezzo",
            "classe",
            name="uq_risultato_run_segmento_prezzo_classe",
            postgresql_nulls_not_distinct=True,
        ),
    )

    # No separate index on run_id: the unique constraint already starts with it.
    run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("run_simulazione.id", ondelete="CASCADE"))
    segmento: Mapped[str] = mapped_column(String(100))
    prezzo: Mapped[Decimal | None] = mapped_column(Money)
    classe: Mapped[str] = mapped_column(String(10))
    quota: Mapped[float] = mapped_column(Float)
    intervallo_basso: Mapped[float] = mapped_column(Float)
    intervallo_alto: Mapped[float] = mapped_column(Float)
    affidabilita: Mapped[float] = mapped_column(Float)
    n_risposte: Mapped[int] = mapped_column(Integer)


class Scenario(IdMixin, TimestampMixin, Base):
    """Variante di un test con alcuni parametri cambiati (step 7)."""

    __tablename__ = "scenario"

    test_id: Mapped[uuid.UUID] = _test_fk()
    test_variante_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("test.id", ondelete="SET NULL"), index=True
    )
    nome: Mapped[str] = mapped_column(String(200))
    parametri: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict, server_default="{}")
