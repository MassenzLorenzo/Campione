"""Interfacce dei provider. Solo i moduli in questa cartella importano gli SDK dei provider."""

from collections.abc import Sequence
from typing import Protocol

from llm.types import ChatRequest, ChatResult, EmbedResult


class ChatProvider(Protocol):
    name: str
    model: str

    async def chat(self, request: ChatRequest) -> ChatResult: ...


class EmbedProvider(Protocol):
    name: str
    model: str

    async def embed(self, texts: Sequence[str]) -> EmbedResult: ...
