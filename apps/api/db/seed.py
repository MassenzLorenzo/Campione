"""Crea un test demo con il suo prodotto e il target. Si può rilanciare: non crea doppioni.

Uso: uv run python -m db.seed
"""

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from db.models import Prodotto, Target, Test
from db.session import get_session_factory
from motore.profili import Target as Filtro
from motore.target import riepiloga
from schemas.target import TargetInput

# Invented product, no real brand: it only shows what a filled-in step 1 looks like.
NOME_TEST_DEMO = "Demo · Crema spalmabile al pistacchio"
TARGET_DEMO = TargetInput(fasce_eta=["25-34", "35-44"])


def seed_demo(session: Session) -> Test:
    """Return the demo test, creating it only if it does not exist yet."""
    existing = session.scalars(select(Test).where(Test.nome == NOME_TEST_DEMO)).first()
    if existing is not None:
        return existing

    test = Test(nome=NOME_TEST_DEMO, step_corrente=2)
    session.add(test)
    session.flush()
    session.add_all(
        [
            Prodotto(
                test_id=test.id,
                nome="Crema spalmabile al pistacchio",
                categoria="food",
                descrizione=(
                    "Crema dolce spalmabile con pistacchio, senza olio di palma. "
                    "Pensata per la colazione e la merenda."
                ),
                confezione="Vasetto di vetro da 200 g",
                prezzo_indicativo=Decimal("6.90"),
                canale_vendita="e-commerce del brand",
            ),
            Target(
                test_id=test.id,
                filtri=TARGET_DEMO.model_dump(),
                n_profili=riepiloga(Filtro(fasce_eta=frozenset(TARGET_DEMO.fasce_eta))).n_profili,
            ),
        ]
    )
    session.commit()
    return test


def main() -> None:
    with get_session_factory()() as session:
        test = seed_demo(session)
        print(f"Test demo pronto: {test.id}")


if __name__ == "__main__":
    main()
