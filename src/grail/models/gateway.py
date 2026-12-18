"""The provider-independent model gateway boundary.

:class:`ModelGateway` is the contract every provider adapter implements and the
only type application intelligence components should depend on
(ARCHITECTURE.md §15.1).  It is a :class:`typing.Protocol`, so adapters do not
need to inherit from it — conformance is structural — which keeps the boundary
free of an inheritance coupling and makes test doubles trivial.

The gateway exposes the three capabilities required by the first agents and
validated against a local Qwen model in M1:

* :meth:`ModelGateway.chat` — plain text generation (#27).
* :meth:`ModelGateway.structured` — JSON / structured output (#28).
* :meth:`ModelGateway.tools` — tool calling (#29).

Not every provider or model supports every capability (ARCHITECTURE.md §15.2);
an adapter that cannot honor a call raises :class:`ModelError`.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, Protocol, runtime_checkable

from grail.models.types import (
    ChatResult,
    Message,
    StructuredResult,
    ToolCallResult,
    ToolDefinition,
)


class ModelError(Exception):
    """Base class for all errors raised by a model gateway adapter.

    Callers can catch :class:`ModelError` to handle any gateway failure
    uniformly, or catch a specific subclass for finer control.
    """


class ModelTimeoutError(ModelError):
    """The provider did not respond within the configured timeout."""


class ModelRequestError(ModelError):
    """The provider rejected the request or returned an error status.

    Attributes:
        status_code:  HTTP status code returned by the provider, when known.
    """

    def __init__(self, message: str, *, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


class ModelResponseError(ModelError):
    """The provider's response could not be parsed into a gateway type.

    Raised, for example, when a structured-output call returns text that is not
    valid JSON, or when a response is missing required fields.
    """


@runtime_checkable
class ModelGateway(Protocol):
    """Provider-independent interface for invoking a language model.

    Implementations translate these calls to a concrete provider API and map
    provider responses back onto the provider-neutral types in
    :mod:`grail.models.types`.  All methods raise :class:`ModelError` (or a
    subclass) on failure and must not leak provider-specific exceptions.
    """

    async def chat(
        self,
        messages: Sequence[Message],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> ChatResult:
        """Generate a plain-text assistant response.

        Args:
            messages:     Conversation so far, oldest first.
            temperature:  Sampling temperature; ``None`` uses the provider
                          default.
            max_tokens:   Maximum tokens to generate; ``None`` uses the
                          provider default.

        Returns:
            The assistant's response with usage, when reported.

        Raises:
            ModelError: On timeout, request rejection, or unparseable response.
        """
        ...

    async def structured(
        self,
        messages: Sequence[Message],
        *,
        schema: dict[str, Any],
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> StructuredResult:
        """Generate a response constrained to a JSON schema.

        The adapter asks the provider for JSON output and parses it.  Validating
        the parsed object against a typed model is the caller's responsibility
        (ARCHITECTURE.md §9: invalid structured output triggers bounded retry in
        the application layer, not here).

        Args:
            messages:     Conversation so far, oldest first.
            schema:       JSON Schema the output should conform to.
            temperature:  Sampling temperature; ``None`` uses the provider
                          default.
            max_tokens:   Maximum tokens to generate; ``None`` uses the
                          provider default.

        Returns:
            The parsed object alongside the raw text it came from.

        Raises:
            ModelResponseError: If the response is not valid JSON.
            ModelError:         On timeout or request rejection.
        """
        ...

    async def tools(
        self,
        messages: Sequence[Message],
        *,
        tools: Sequence[ToolDefinition],
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> ToolCallResult:
        """Offer tools to the model and return any tool calls it requests.

        The gateway does not execute tools; it reports what the model wants to
        call.  The caller executes the tool, appends a ``tool`` role
        :class:`~grail.models.types.Message`, and continues the conversation.

        Args:
            messages:     Conversation so far, oldest first.
            tools:        Tools the model may call.
            temperature:  Sampling temperature; ``None`` uses the provider
                          default.
            max_tokens:   Maximum tokens to generate; ``None`` uses the
                          provider default.

        Returns:
            Any assistant text plus the requested tool calls.

        Raises:
            ModelError: On timeout, request rejection, or unparseable response.
        """
        ...
