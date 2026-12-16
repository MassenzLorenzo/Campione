"""Registro di una run: ogni chiamata con token e costo, e i totali da salvare sulla run."""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

FOUR_PLACES = Decimal("0.0001")


@dataclass(frozen=True)
class CallRecord:
    """One call. `cached` calls cost nothing and do not count as model calls."""

    kind: str  # "chat" or "embed"
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal
    cached: bool
    attempts: int
    # Model whose price was used. It differs from `model` only when a server-side fallback
    # answered with a model missing from the price list: then the requested model's price is used.
    priced_as: str = ""


@dataclass(frozen=True)
class RunTotals:
    """What a run saves: the columns of `run_simulazione` with the same names."""

    n_chiamate: int
    token_input: int
    token_output: int
    costo_usd: Decimal


class RunLedger:
    def __init__(self) -> None:
        self._records: list[CallRecord] = []

    def add(self, record: CallRecord) -> None:
        self._records.append(record)

    @property
    def records(self) -> tuple[CallRecord, ...]:
        return tuple(self._records)

    @property
    def cache_hits(self) -> int:
        return sum(1 for r in self._records if r.cached)

    @property
    def retries(self) -> int:
        return sum(r.attempts - 1 for r in self._records if not r.cached)

    def totals(self) -> RunTotals:
        billed = [r for r in self._records if not r.cached]
        cost = sum((r.cost_usd for r in billed), Decimal(0))
        return RunTotals(
            n_chiamate=len(billed),
            token_input=sum(r.input_tokens for r in billed),
            token_output=sum(r.output_tokens for r in billed),
            costo_usd=cost.quantize(FOUR_PLACES, rounding=ROUND_HALF_UP),
        )


def cost_eur(cost_usd: Decimal, eur_per_usd: Decimal | None) -> Decimal | None:
    """Convert with the rate set in LLM_EUR_PER_USD. No rate, no conversion: we never guess it."""
    if eur_per_usd is None:
        return None
    return (cost_usd * eur_per_usd).quantize(FOUR_PLACES, rounding=ROUND_HALF_UP)
