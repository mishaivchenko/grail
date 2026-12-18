"""Provider-independent model gateway.

This package defines Grail's boundary between application intelligence
components and concrete language-model providers (ARCHITECTURE.md §15).

The public surface is:

* :mod:`grail.models.types` — provider-neutral request/response/usage types.
* :mod:`grail.models.gateway` — the :class:`~grail.models.gateway.ModelGateway`
  protocol describing the capabilities agents may use, plus the
  :class:`~grail.models.gateway.ModelError` hierarchy.
* :mod:`grail.models.openai_compatible` — one concrete adapter
  (:class:`~grail.models.openai_compatible.OpenAICompatibleGateway`) targeting
  any OpenAI ``/v1`` endpoint, covering local Ollama/Qwen now and remote
  providers later behind the same interface.
"""

from grail.models.gateway import (
    ModelError,
    ModelGateway,
    ModelRequestError,
    ModelResponseError,
    ModelTimeoutError,
)
from grail.models.openai_compatible import OpenAICompatibleGateway
from grail.models.types import (
    ChatResult,
    Message,
    Role,
    StructuredResult,
    ToolCall,
    ToolCallResult,
    ToolDefinition,
    Usage,
)

__all__ = [
    "ChatResult",
    "Message",
    "ModelError",
    "ModelGateway",
    "ModelRequestError",
    "ModelResponseError",
    "ModelTimeoutError",
    "OpenAICompatibleGateway",
    "Role",
    "StructuredResult",
    "ToolCall",
    "ToolCallResult",
    "ToolDefinition",
    "Usage",
]
