"""Schema iniziale: test, prodotto, target, run_simulazione, risposta_simulata, risultato, scenario.

Revision ID: 0001
Revises:
Create Date: 2026-12-16 10:25:17.601074

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "0001"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Crea le 7 tabelle del prototipo (INF-03)."""
    op.create_table(
        "test",
        sa.Column("nome", sa.String(length=200), nullable=False),
        sa.Column("step_corrente", sa.Integer(), server_default="1", nullable=False),
        sa.Column("prezzo_scelto", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("step_corrente BETWEEN 1 AND 8", name=op.f("ck_test_step_corrente")),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_test")),
    )
    op.create_table(
        "prodotto",
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column("nome", sa.String(length=200), nullable=False),
        sa.Column("categoria", sa.String(length=100), nullable=False),
        sa.Column("descrizione", sa.Text(), nullable=False),
        sa.Column("confezione", sa.Text(), nullable=True),
        sa.Column("prezzo_indicativo", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "prezzo_indicativo > 0", name=op.f("ck_prodotto_prezzo_indicativo_positivo")
        ),
        sa.ForeignKeyConstraint(
            ["test_id"], ["test.id"], name=op.f("fk_prodotto_test_id_test"), ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_prodotto")),
        sa.UniqueConstraint("test_id", name=op.f("uq_prodotto_test_id")),
    )
    op.create_table(
        "run_simulazione",
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column("tipo", sa.String(length=20), nullable=False),
        sa.Column("stato", sa.String(length=20), server_default="in_coda", nullable=False),
        sa.Column("seed", sa.BigInteger(), nullable=False),
        sa.Column("modello", sa.String(length=100), nullable=False),
        sa.Column("versione_prompt", sa.String(length=50), nullable=False),
        sa.Column(
            "costo_eur", sa.Numeric(precision=10, scale=4), server_default="0", nullable=False
        ),
        sa.Column("errore", sa.Text(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "stato IN ('in_coda', 'in_corso', 'completata', 'fallita')",
            name=op.f("ck_run_simulazione_stato"),
        ),
        sa.CheckConstraint(
            "tipo IN ('compreresti', 'prezzo')", name=op.f("ck_run_simulazione_tipo")
        ),
        sa.CheckConstraint("costo_eur >= 0", name=op.f("ck_run_simulazione_costo_non_negativo")),
        sa.ForeignKeyConstraint(
            ["test_id"],
            ["test.id"],
            name=op.f("fk_run_simulazione_test_id_test"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_run_simulazione")),
    )
    op.create_index(
        op.f("ix_run_simulazione_test_id"), "run_simulazione", ["test_id"], unique=False
    )
    op.create_table(
        "scenario",
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column("test_variante_id", sa.Uuid(), nullable=True),
        sa.Column("nome", sa.String(length=200), nullable=False),
        sa.Column(
            "parametri",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default="{}",
            nullable=False,
        ),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["test_id"], ["test.id"], name=op.f("fk_scenario_test_id_test"), ondelete="CASCADE"
        ),
        sa.ForeignKeyConstraint(
            ["test_variante_id"],
            ["test.id"],
            name=op.f("fk_scenario_test_variante_id_test"),
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_scenario")),
    )
    op.create_index(op.f("ix_scenario_test_id"), "scenario", ["test_id"], unique=False)
    op.create_index(
        op.f("ix_scenario_test_variante_id"), "scenario", ["test_variante_id"], unique=False
    )
    op.create_table(
        "target",
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column(
            "filtri", postgresql.JSONB(astext_type=sa.Text()), server_default="{}", nullable=False
        ),
        sa.Column("n_profili", sa.Integer(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("n_profili > 0", name=op.f("ck_target_n_profili_positivo")),
        sa.ForeignKeyConstraint(
            ["test_id"], ["test.id"], name=op.f("fk_target_test_id_test"), ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_target")),
        sa.UniqueConstraint("test_id", name=op.f("uq_target_test_id")),
    )
    op.create_table(
        "risposta_simulata",
        sa.Column("run_id", sa.Uuid(), nullable=False),
        sa.Column("profilo", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("segmento", sa.String(length=100), nullable=False),
        sa.Column("prezzo", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("commento", sa.Text(), nullable=False),
        sa.Column("distribuzione", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("classe", sa.String(length=10), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "classe IN ('si', 'forse', 'no')", name=op.f("ck_risposta_simulata_classe")
        ),
        sa.ForeignKeyConstraint(
            ["run_id"],
            ["run_simulazione.id"],
            name=op.f("fk_risposta_simulata_run_id_run_simulazione"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_risposta_simulata")),
    )
    op.create_index(
        op.f("ix_risposta_simulata_run_id"), "risposta_simulata", ["run_id"], unique=False
    )
    op.create_table(
        "risultato",
        sa.Column("run_id", sa.Uuid(), nullable=False),
        sa.Column("segmento", sa.String(length=100), nullable=False),
        sa.Column("prezzo", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("classe", sa.String(length=10), nullable=False),
        sa.Column("quota", sa.Float(), nullable=False),
        sa.Column("intervallo_basso", sa.Float(), nullable=False),
        sa.Column("intervallo_alto", sa.Float(), nullable=False),
        sa.Column("affidabilita", sa.Float(), nullable=False),
        sa.Column("n_risposte", sa.Integer(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("classe IN ('si', 'forse', 'no')", name=op.f("ck_risultato_classe")),
        sa.CheckConstraint(
            "0 <= intervallo_basso AND intervallo_basso <= quota "
            "AND quota <= intervallo_alto AND intervallo_alto <= 1",
            name=op.f("ck_risultato_intervallo_contiene_quota"),
        ),
        sa.CheckConstraint("affidabilita BETWEEN 0 AND 1", name=op.f("ck_risultato_affidabilita")),
        sa.CheckConstraint("n_risposte > 0", name=op.f("ck_risultato_n_risposte_positivo")),
        sa.ForeignKeyConstraint(
            ["run_id"],
            ["run_simulazione.id"],
            name=op.f("fk_risultato_run_id_run_simulazione"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_risultato")),
        sa.UniqueConstraint(
            "run_id",
            "segmento",
            "prezzo",
            "classe",
            name="uq_risultato_run_segmento_prezzo_classe",
            postgresql_nulls_not_distinct=True,
        ),
    )


def downgrade() -> None:
    """Elimina le tabelle in ordine inverso alle chiavi esterne."""
    op.drop_table("risultato")
    op.drop_index(op.f("ix_risposta_simulata_run_id"), table_name="risposta_simulata")
    op.drop_table("risposta_simulata")
    op.drop_table("target")
    op.drop_index(op.f("ix_scenario_test_variante_id"), table_name="scenario")
    op.drop_index(op.f("ix_scenario_test_id"), table_name="scenario")
    op.drop_table("scenario")
    op.drop_index(op.f("ix_run_simulazione_test_id"), table_name="run_simulazione")
    op.drop_table("run_simulazione")
    op.drop_table("prodotto")
    op.drop_table("test")
