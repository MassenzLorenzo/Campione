"""Anthropic provider tested against a fake HTTP transport: no network, no real model."""

import asyncio
import json
from typing import Any

import anthropic
import httpx2
import pytest

from llm.errors import PermanentLLMError, TransientLLMError
from llm.providers.anthropic import FALLBACK_BETA, AnthropicProvider
from llm.types import ChatRequest, Message


def _message(stop_reason: str = "end_turn", model: str = "claude-opus-5-5") -> dict[str, Any]:
    return {
        "id": "msg_test",
        "type": "message",
        "role": "assistant",
        "model": model,
        "content": [{"type": "text", "text": "Mi piace, "}, {"type": "text", "text": "la prendo."}],
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": {"input_tokens": 120, "output_tokens": 30},
    }


class _Transport:
    """Answers every request with the same status and body, and keeps the requests."""

    def __init__(self, status: int, body: dict[str, Any]) -> None:
        self.status = status
        self.body = body
        self.requests: list[httpx2.Request] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return httpx2.Response(self.status, json=self.body)


def _provider(transport: _Transport) -> AnthropicProvider:
    client = anthropic.AsyncAnthropic(
        api_key="chiave-di-prova",
        max_retries=0,
        http_client=anthropic.DefaultAsyncHttpxClient(transport=httpx2.MockTransport(transport)),
    )
    return AnthropicProvider("claude-opus-5-5", client=client)


REQUEST = ChatRequest(
    messages=(Message("user", "Cosa ne pensi?"),),
    system="Sei una cliente di 34 anni.",
    max_tokens=2000,
    seed=7,
    effort="low",
)


def test_sends_model_system_messages_effort_and_fallbacks() -> None:
    transport = _Transport(200, _message())
    result = asyncio.run(_provider(transport).chat(REQUEST))

    sent = transport.requests[0]
    body = json.loads(sent.content)
    assert body["model"] == "claude-opus-5-5"
    assert body["system"] == "Sei una cliente di 34 anni."
    assert body["messages"] == [{"role": "user", "content": "Cosa ne pensi?"}]
    assert body["max_tokens"] == 2000
    assert body["output_config"] == {"effort": "low"}
    assert body["fallbacks"] == "default"
    assert FALLBACK_BETA in sent.headers["anthropic-beta"]
    assert "seed" not in body  # the API has no seed: reproducibility comes from the cache

    assert result.text == "Mi piace, la prendo."
    assert result.usage.input_tokens == 120
    assert result.usage.output_tokens == 30
    assert result.stop_reason == "end_turn"


def test_reports_the_model_that_actually_answered() -> None:
    transport = _Transport(200, _message(model="claude-opus-4-8"))
    assert asyncio.run(_provider(transport).chat(REQUEST)).model == "claude-opus-4-8"


def test_refusal_is_returned_not_raised() -> None:
    body = _message(stop_reason="refusal")
    body["content"] = []
    result = asyncio.run(_provider(_Transport(200, body)).chat(REQUEST))
    assert result.stop_reason == "refusal"
    assert result.text == ""


@pytest.mark.parametrize("status", [429, 500, 529])
def test_rate_limit_and_server_errors_are_transient(status: int) -> None:
    error = {"type": "error", "error": {"type": "overloaded_error", "message": "occupato"}}
    with pytest.raises(TransientLLMError):
        asyncio.run(_provider(_Transport(status, error)).chat(REQUEST))


@pytest.mark.parametrize("status", [400, 401, 403])
def test_request_and_auth_errors_are_permanent(status: int) -> None:
    error = {"type": "error", "error": {"type": "invalid_request_error", "message": "no"}}
    with pytest.raises(PermanentLLMError):
        asyncio.run(_provider(_Transport(status, error)).chat(REQUEST))
