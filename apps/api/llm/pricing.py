"""Listino dei modelli, in dollari per milione di token.

Fonte: https://platform.claude.com/docs/en/about-claude/pricing, consultata il 2026-12-16.
Sono i prezzi base dell'API diretta di Anthropic, con inferenza globale (nessun `inference_geo`),
senza Batch API, prompt caching o fast mode, che questo modulo non usa.
Se il listino cambia, si aggiorna qui con la nuova data.
"""

from dataclasses import dataclass
from decimal import Decimal

from llm.errors import LLMConfigError
from llm.types import Usage

PRICING_SOURCE = "https://platform.claude.com/docs/en/about-claude/pricing"
PRICING_CHECKED_ON = "2026-12-16"
MILLION = Decimal(1_000_000)


@dataclass(frozen=True)
class Price:
    input_per_mtok: Decimal
    output_per_mtok: Decimal
    # Claude Haiku 5.5 costs more when the prompt is over 100,000 tokens.
    long_prompt_over: int | None = None
    long_input_per_mtok: Decimal | None = None
    long_output_per_mtok: Decimal | None = None


PRICES_USD: dict[str, Price] = {
    "claude-opus-5-5": Price(Decimal("4"), Decimal("20")),
    "claude-sonnet-5-5": Price(Decimal("2"), Decimal("10")),
    "claude-haiku-5-5": Price(
        Decimal("0.10"),
        Decimal("0.50"),
        long_prompt_over=100_000,
        long_input_per_mtok=Decimal("0.50"),
        long_output_per_mtok=Decimal("2.50"),
    ),
    # Fake provider used in tests and local runs: it costs nothing.
    "fake": Price(Decimal(0), Decimal(0)),
}


def has_price(model: str) -> bool:
    return model in PRICES_USD


def cost_usd(model: str, usage: Usage) -> Decimal:
    """Cost of one call in dollars. Raises LLMConfigError if the model is not in the list."""
    price = PRICES_USD.get(model)
    if price is None:
        raise LLMConfigError(
            f"Nessun prezzo per il modello {model!r}: aggiungilo in llm/pricing.py"
        )
    input_rate, output_rate = price.input_per_mtok, price.output_per_mtok
    if price.long_prompt_over is not None and usage.input_tokens > price.long_prompt_over:
        input_rate = price.long_input_per_mtok or input_rate
        output_rate = price.long_output_per_mtok or output_rate
    total = usage.input_tokens * input_rate + usage.output_tokens * output_rate
    return total / MILLION
