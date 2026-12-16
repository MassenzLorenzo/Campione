from decimal import Decimal

import pytest

from llm.errors import LLMConfigError
from llm.ledger import cost_eur
from llm.pricing import cost_usd
from llm.types import Usage


def test_opus_cost_uses_the_list_price() -> None:
    # 4 $ per million input tokens, 20 $ per million output tokens.
    cost = cost_usd("claude-opus-5-5", Usage(input_tokens=1_000, output_tokens=500))
    assert cost == Decimal("0.004") + Decimal("0.01")


def test_haiku_switches_to_the_long_prompt_price_over_100k_tokens() -> None:
    short = cost_usd("claude-haiku-5-5", Usage(input_tokens=100_000, output_tokens=0))
    long = cost_usd("claude-haiku-5-5", Usage(input_tokens=100_001, output_tokens=0))
    assert short == Decimal("0.01")
    assert long == Decimal("100001") * Decimal("0.50") / Decimal(1_000_000)


def test_fake_model_costs_nothing() -> None:
    assert cost_usd("fake", Usage(input_tokens=10, output_tokens=10)) == 0


def test_unknown_model_has_no_price() -> None:
    with pytest.raises(LLMConfigError):
        cost_usd("modello-sconosciuto", Usage(input_tokens=1, output_tokens=1))


def test_euro_conversion_needs_a_rate() -> None:
    assert cost_eur(Decimal("1.00"), None) is None
    assert cost_eur(Decimal("1.00"), Decimal("0.9")) == Decimal("0.9000")
