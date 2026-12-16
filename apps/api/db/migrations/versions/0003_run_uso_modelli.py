"""Uso dei modelli per ogni run (MOT-01): numero di chiamate, token e costo in dollari.

Il livello `llm` restituisce questi totali alla fine di una run (`RunLedger.totals()`).
Il costo si salva in dollari, la valuta del listino; `costo_eur` resta e si compila solo
quando è impostato un cambio (`LLM_EUR_PER_USD`). Le righe già presenti partono da zero.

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

USO_NON_NEGATIVO = "n_chiamate >= 0 AND token_input >= 0 AND token_output >= 0 AND costo_usd >= 0"


def upgrade() -> None:
    op.add_column(
        "run_simulazione",
        sa.Column("n_chiamate", sa.Integer(), server_default="0", nullable=False),
    )
    op.add_column(
        "run_simulazione",
        sa.Column("token_input", sa.BigInteger(), server_default="0", nullable=False),
    )
    op.add_column(
        "run_simulazione",
        sa.Column("token_output", sa.BigInteger(), server_default="0", nullable=False),
    )
    op.add_column(
        "run_simulazione",
        sa.Column(
            "costo_usd", sa.Numeric(precision=10, scale=4), server_default="0", nullable=False
        ),
    )
    op.create_check_constraint(
        op.f("ck_run_simulazione_uso_non_negativo"), "run_simulazione", USO_NON_NEGATIVO
    )


def downgrade() -> None:
    op.drop_constraint(
        op.f("ck_run_simulazione_uso_non_negativo"), "run_simulazione", type_="check"
    )
    op.drop_column("run_simulazione", "costo_usd")
    op.drop_column("run_simulazione", "token_output")
    op.drop_column("run_simulazione", "token_input")
    op.drop_column("run_simulazione", "n_chiamate")
