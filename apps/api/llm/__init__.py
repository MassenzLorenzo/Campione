"""Unico punto di contatto con i modelli (regola 2 di docs/architettura.md).

Il resto del codice usa solo quello che è esportato qui: nessun altro modulo importa
direttamente l'SDK di un provider.
"""

from llm.client import LLMClient
from llm.errors import (
    LLMConfigError,
    LLMError,
    LLMTimeoutError,
    PermanentLLMError,
    TransientLLMError,
)
from llm.factory import build_client
from llm.ledger import RunLedger, RunTotals, cost_eur
from llm.settings import LLMSettings
from llm.types import ChatRequest, ChatResult, EmbedResult, Message, Usage

__all__ = [
    "ChatRequest",
    "ChatResult",
    "EmbedResult",
    "LLMClient",
    "LLMConfigError",
    "LLMError",
    "LLMSettings",
    "LLMTimeoutError",
    "Message",
    "PermanentLLMError",
    "RunLedger",
    "RunTotals",
    "TransientLLMError",
    "Usage",
    "build_client",
    "cost_eur",
]
