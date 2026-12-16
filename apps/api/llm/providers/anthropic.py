"""Provider Anthropic (API Claude). È l'unico file del progetto che importa l'SDK `anthropic`.

- I retry li fa il nostro client (llm/client.py), quindi l'SDK ha `max_retries=0`: così il
  comportamento è lo stesso con ogni provider e si prova con il provider finto.
- `fallbacks="default"`: se il modello rifiuta per motivi di policy, l'API riprova sul modello
  di riserva scelto da Anthropic nella stessa chiamata. Su un modello che non lo supporta la
  richiesta gira sul modello richiesto e basta.
- Anthropic non offre embedding: per quelli c'è EMBED_PROVIDER.
"""

from typing import Any

import anthropic
from anthropic.types.beta import (
    BetaAssistantMessageParam,
    BetaMessageParam,
    BetaUserMessageParam,
)

from llm.errors import PermanentLLMError, TransientLLMError
from llm.types import ChatRequest, ChatResult, Message, Usage

FALLBACK_BETA = "server-side-fallback-2026-07-01"

# Errors that can go away by waiting: rate limit (429), overload and server errors (5xx),
# network problems and timeouts, conflicts and request timeouts from the server (409, 408).
_TRANSIENT_ERRORS: tuple[type[Exception], ...] = (
    anthropic.RateLimitError,
    anthropic.InternalServerError,
    anthropic.APIConnectionError,
    anthropic.ConflictError,
    anthropic.RequestTimeoutError,
)


class AnthropicProvider:
    name = "anthropic"

    def __init__(
        self,
        model: str,
        *,
        api_key: str | None = None,
        timeout_s: float = 120.0,
        client: anthropic.AsyncAnthropic | None = None,
    ) -> None:
        self.model = model
        # Without api_key the SDK uses ANTHROPIC_API_KEY or an `ant auth login` profile.
        self._client = client or anthropic.AsyncAnthropic(
            api_key=api_key, max_retries=0, timeout=timeout_s
        )

    async def chat(self, request: ChatRequest) -> ChatResult:
        messages = [_to_param(m) for m in request.messages]
        options: dict[str, Any] = {}
        if request.system:
            options["system"] = request.system
        if request.effort:
            options["output_config"] = {"effort": request.effort}
        try:
            response = await self._client.beta.messages.create(
                model=self.model,
                max_tokens=request.max_tokens,
                messages=messages,
                betas=[FALLBACK_BETA],
                fallbacks="default",
                **options,
            )
        except _TRANSIENT_ERRORS as error:
            raise TransientLLMError(f"Anthropic non disponibile per ora: {error}") from error
        except anthropic.APIStatusError as error:
            raise PermanentLLMError(
                f"Anthropic ha rifiutato la richiesta ({error.status_code}): {error.message}"
            ) from error

        text = "".join(block.text for block in response.content if block.type == "text")
        return ChatResult(
            text=text,
            model=response.model,
            usage=Usage(
                input_tokens=response.usage.input_tokens,
                output_tokens=response.usage.output_tokens,
            ),
            stop_reason=response.stop_reason or "",
        )


def _to_param(message: Message) -> BetaMessageParam:
    if message.role == "user":
        return BetaUserMessageParam(role="user", content=message.content)
    return BetaAssistantMessageParam(role="assistant", content=message.content)
