"""Tipi comuni a tutti i provider: richiesta, risposta e token usati."""

from dataclasses import dataclass, field
from typing import Literal

Role = Literal["user", "assistant"]
Effort = Literal["low", "medium", "high", "xhigh", "max"]


@dataclass(frozen=True)
class Message:
    role: Role
    content: str


@dataclass(frozen=True)
class ChatRequest:
    """One chat call. `seed` is part of the cache key: same request + same seed = same answer.

    Anthropic's API has no seed parameter, so reproducibility comes from the cache, not from
    the provider. The fake provider uses the seed directly.
    """

    messages: tuple[Message, ...]
    system: str | None = None
    max_tokens: int = 16000
    seed: int = 0
    effort: Effort | None = None


@dataclass(frozen=True)
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0


@dataclass(frozen=True)
class ChatResult:
    """`model` is the model that actually answered (it can differ after a server-side fallback).

    `stop_reason` is passed through from the provider: "end_turn" for a complete answer,
    "max_tokens" if it was cut, "refusal" if the model declined. The caller decides what to do.
    """

    text: str
    model: str
    usage: Usage
    stop_reason: str
    cached: bool = False


@dataclass(frozen=True)
class EmbedResult:
    vectors: tuple[tuple[float, ...], ...]
    model: str
    usage: Usage = field(default_factory=Usage)
