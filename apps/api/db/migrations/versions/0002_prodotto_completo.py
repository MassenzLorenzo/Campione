"""Scheda prodotto completa per S1-01: canale di vendita, immagine e categorie ammesse.

Allinea la tabella `prodotto` al contratto API (CTR-01):
- nuove colonne `canale_vendita` (obbligatoria) e `immagine_url` (facoltativa);
- `confezione` e `prezzo_indicativo` diventano obbligatorie, come nel contratto;
- `categoria` accetta solo food, beauty, altro. Le righe già presenti vengono convertite:
  quelle che iniziano con "food" diventano food, con "beauty" o "cosmetic" beauty,
  le altre altro. Il downgrade non ripristina i testi originali delle categorie.

Revision ID: 0002
Revises: 0001
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0002"
down_revision: str | Sequence[str] | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

CANALE_NON_INDICATO = "non indicato"


def upgrade() -> None:
    op.execute(
        """
        UPDATE prodotto SET categoria = CASE
            WHEN lower(categoria) LIKE 'food%' THEN 'food'
            WHEN lower(categoria) LIKE 'beauty%' OR lower(categoria) LIKE 'cosmetic%' THEN 'beauty'
            ELSE 'altro'
        END
        """
    )
    op.create_check_constraint("categoria", "prodotto", "categoria IN ('food', 'beauty', 'altro')")

    # Existing rows get a placeholder, then the default goes away: new rows must say it.
    op.add_column(
        "prodotto",
        sa.Column(
            "canale_vendita",
            sa.String(length=120),
            nullable=False,
            server_default=CANALE_NON_INDICATO,
        ),
    )
    op.alter_column("prodotto", "canale_vendita", server_default=None)
    op.add_column("prodotto", sa.Column("immagine_url", sa.Text(), nullable=True))

    op.alter_column("prodotto", "confezione", existing_type=sa.Text(), nullable=False)
    op.alter_column(
        "prodotto",
        "prezzo_indicativo",
        existing_type=sa.Numeric(precision=10, scale=2),
        nullable=False,
    )


def downgrade() -> None:
    op.alter_column(
        "prodotto",
        "prezzo_indicativo",
        existing_type=sa.Numeric(precision=10, scale=2),
        nullable=True,
    )
    op.alter_column("prodotto", "confezione", existing_type=sa.Text(), nullable=True)
    op.drop_column("prodotto", "immagine_url")
    op.drop_column("prodotto", "canale_vendita")
    op.drop_constraint("categoria", "prodotto", type_="check")
