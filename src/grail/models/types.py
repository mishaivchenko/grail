"""Provider-neutral request and response types for the model gateway.

These types describe *what* Grail asks a model to do and *what* it gets back,
independent of any provider's wire format.  Concrete adapters (for example
:class:`grail.models.openai_compatible.OpenAICompatibleGateway`) translate
between these types and a provider API.  Keeping them provider-neutral is the
point of the gateway boundary (ARCHITECTURE.md §15.1): application intelligence
components depend only on this module, never on a provider SDK.

All models are immutable (``frozen``) pydantic models so that a request cannot
be mutated after it is handed to an adapter.
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

Role = Literal["system", "user", "assistant", "tool"]
"""The author of a :class:`Message` in a conversation."""


class Message(BaseModel):
    """A single turn in a conversation.

    Attributes:
        role:           Who authored the message.
        content:        The textual content.  May be empty for an assistant
                        message that only carries tool calls.
        tool_call_id:   For a ``tool`` message, the id of the tool call this
                        message is responding to.  ``None`` otherwise.
        name:           Optional name of the tool, for ``tool`` messages.
    """

    model_config = ConfigDict(frozen=True)

    role: Role
    content: str = ""
    tool_call_id: str | None = None
    name: str | None = None


class Usage(BaseModel):
    """Token accounting for a single model call.

    Fields are optional because not every provider reports usage.  When a
    provider omits a value it is left as ``None`` rather than guessed.

    Attributes:
        prompt_tokens:      Tokens consumed by the input.
        completion_tokens:  Tokens produced in the output.
        total_tokens:       Sum reported by the provider, when available.
    """

    model_config = ConfigDict(frozen=True)

    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    total_tokens: int | None = None


class ToolDefinition(BaseModel):
    """A tool the model may choose to call.

    Attributes:
        name:         Unique tool name the model uses to reference the tool.
        description:  Natural-language description guiding when to call it.
        parameters:   JSON Schema object describing the tool's arguments.
    """

    model_config = ConfigDict(frozen=True)

    name: str
    description: str = ""
    parameters: dict[str, Any] = Field(default_factory=dict)


class ToolCall(BaseModel):
    """A single tool invocation requested by the model.

    Attributes:
        id:         Provider-assigned identifier used to correlate the result.
        name:       Name of the tool the model wants to call.
        arguments:  Parsed JSON arguments for the call.  Empty if the model
                    returned no (or unparseable) arguments.
    """

    model_config = ConfigDict(frozen=True)

    id: str
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class ChatResult(BaseModel):
    """Result of a plain chat/completion call.

    Attributes:
        content:        The assistant's textual response.
        model:          The model id reported by the provider, when available.
        usage:          Token accounting, when the provider reports it.
        finish_reason:  Provider-reported reason the generation stopped.
    """

    model_config = ConfigDict(frozen=True)

    content: str
    model: str | None = None
    usage: Usage | None = None
    finish_reason: str | None = None


class StructuredResult(BaseModel):
    """Result of a structured-output call.

    The raw assistant text is always preserved alongside the parsed object so
    that callers can report or debug malformed output.  Validation against a
    caller-supplied type happens in the application layer, not here.

    Attributes:
        data:           The parsed JSON object the model produced.
        raw_content:    The exact assistant text the object was parsed from.
        model:          The model id reported by the provider, when available.
        usage:          Token accounting, when the provider reports it.
        finish_reason:  Provider-reported reason the generation stopped.
    """

    model_config = ConfigDict(frozen=True)

    data: dict[str, Any]
    raw_content: str
    model: str | None = None
    usage: Usage | None = None
    finish_reason: str | None = None


class ToolCallResult(BaseModel):
    """Result of a tool-calling call.

    A model may respond with text, with one or more tool calls, or with both.
    Callers inspect :attr:`tool_calls` to decide whether to execute tools and
    continue the conversation.

    Attributes:
        content:        Any assistant text accompanying the tool calls.
        tool_calls:     Tool invocations the model requested, in order.
        model:          The model id reported by the provider, when available.
        usage:          Token accounting, when the provider reports it.
        finish_reason:  Provider-reported reason the generation stopped.
    """

    model_config = ConfigDict(frozen=True)

    content: str = ""
    tool_calls: tuple[ToolCall, ...] = ()
    model: str | None = None
    usage: Usage | None = None
    finish_reason: str | None = None
