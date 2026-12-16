"""Errori del livello llm. I messaggi sono in italiano perché possono finire nei log delle run."""


class LLMError(Exception):
    """Base class for every error raised by the llm package."""


class LLMConfigError(LLMError):
    """Wrong configuration: unknown provider, model without a price, missing feature."""


class TransientLLMError(LLMError):
    """The call may succeed if repeated: rate limit, overload, network, timeout."""


class LLMTimeoutError(TransientLLMError):
    """The call took longer than the configured timeout."""


class PermanentLLMError(LLMError):
    """Repeating the call will not help: bad request, authentication, permissions."""
