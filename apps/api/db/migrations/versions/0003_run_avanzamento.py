"""Coda delle simulazioni (MOT-03): avanzamento, profili falliti e indice sullo stato.

- `avanzamento`: percentuale da 0 a 100 mostrata dal frontend mentre la run gira;
- `profili_falliti`: quanti clienti simulati non hanno risposto e sono stati saltati;
- indice su `stato`, perché il worker cerca di continuo le run in coda.

Revision ID: 0003
Revises: 0002
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003"
down_revision: str | Sequence[str] | None = "0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "run_simulazione",
        sa.Column("avanzamento", sa.Float(), server_default="0", nullable=False),
    )
    op.add_column(
        "run_simulazione",
        sa.Column("profili_falliti", sa.Integer(), server_default="0", nullable=False),
    )
    op.create_check_constraint("avanzamento", "run_simulazione", "avanzamento BETWEEN 0 AND 100")
    op.create_check_constraint(
        "profili_falliti_non_negativo", "run_simulazione", "profili_falliti >= 0"
    )
    op.create_index(op.f("ix_run_simulazione_stato"), "run_simulazione", ["stato"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_run_simulazione_stato"), table_name="run_simulazione")
    op.drop_constraint("profili_falliti_non_negativo", "run_simulazione", type_="check")
    op.drop_constraint("avanzamento", "run_simulazione", type_="check")
    op.drop_column("run_simulazione", "profili_falliti")
    op.drop_column("run_simulazione", "avanzamento")
