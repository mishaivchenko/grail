"""An OpenAI-compatible adapter for the model gateway.

:class:`OpenAICompatibleGateway` speaks the OpenAI ``/v1/chat/completions`` wire
format over :mod:`httpx`.  That one protocol is spoken by a wide range of
providers, which is exactly why it is the first adapter (ARCHITECTURE.md §15.2):

* **Local Ollama / Qwen** — ``http://127.0.0.1:11434/v1`` (validated in M1).
* **Remote OpenAI-compatible endpoints** — the same code, a different base URL
  and an API key.

The adapter owns translation only.  It maps provider-neutral gateway types
(:mod:`grail.models.types`) to request payloads and back, and normalizes
transport and protocol failures onto the :class:`~grail.models.gateway.ModelError`
hierarchy.  It holds no policy — retries, routing, and fallback live above the
gateway boundary (ARCHITECTURE.md §15.3–15.5).
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from types import TracebackType
from typing import Any, cast

import httpx

from grail.models.gateway import (
    ModelRequestError,
    ModelResponseError,
    ModelTimeoutError,
)
from grail.models.types import (
    ChatResult,
    Message,
    StructuredResult,
    ToolCall,
    ToolCallResult,
    ToolDefinition,
    Usage,
)

_CHAT_COMPLETIONS_PATH = "/chat/completions"
_DEFAULT_TIMEOUT_SECONDS = 60.0


class OpenAICompatibleGateway:
    """A :class:`~grail.models.gateway.ModelGateway` over an OpenAI ``/v1`` API.

    The instance may be used as an async context manager so the underlying
    HTTP client is closed deterministically::

        async with OpenAICompatibleGateway(
            base_url="http://127.0.0.1:11434/v1", model="qwen3:4b-instruct"
        ) as gateway:
            result = await gateway.chat([Message(role="user", content="hi")])

    Args:
        base_url:   Root of the OpenAI-compatible API, e.g.
                    ``http://127.0.0.1:11434/v1``.  A trailing slash is fine.
        model:      Model id to request (e.g. ``qwen3:4b-instruct``).
        api_key:    Bearer token.  Optional; local runtimes typically need none.
        timeout:    Per-request timeout in seconds.
        client:     An existing :class:`httpx.AsyncClient` to reuse.  When
                    supplied, the caller owns its lifecycle and this gateway
                    will not close it.
    """

    def __init__(
        self,
        *,
        base_url: str,
        model: str,
        api_key: str | None = None,
        timeout: float = _DEFAULT_TIMEOUT_SECONDS,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self._model = model
        self._owns_client = client is None
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        self._client = client or httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            headers=headers,
            timeout=timeout,
        )

    async def __aenter__(self) -> OpenAICompatibleGateway:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        """Close the underlying HTTP client if this gateway created it."""
        if self._owns_client:
            await self._client.aclose()

    # -- Capabilities -----------------------------------------------------

    async def chat(
        self,
        messages: Sequence[Message],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> ChatResult:
        """See :meth:`grail.models.gateway.ModelGateway.chat`."""
        payload = self._base_payload(messages, temperature, max_tokens)
        data = await self._post(payload)
        choice = self._first_choice(data)
        message = self._choice_message(choice)
        return ChatResult(
            content=_as_str(message.get("content")),
            model=_opt_str(data.get("model")),
            usage=_parse_usage(data.get("usage")),
            finish_reason=_opt_str(choice.get("finish_reason")),
        )

    async def structured(
        self,
        messages: Sequence[Message],
        *,
        schema: dict[str, Any],
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> StructuredResult:
        """See :meth:`grail.models.gateway.ModelGateway.structured`."""
        payload = self._base_payload(messages, temperature, max_tokens)
        # json_schema is the richest OpenAI-compatible mode; providers that only
        # understand the simpler json_object form (Ollama included) ignore the
        # schema body and still return a JSON object, which we then parse.
        payload["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": "structured_output",
                "schema": schema,
                "strict": True,
            },
        }
        data = await self._post(payload)
        choice = self._first_choice(data)
        raw = _as_str(self._choice_message(choice).get("content"))
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as err:
            raise ModelResponseError(
                f"structured output was not valid JSON: {err}"
            ) from err
        obj = _as_dict(parsed)
        if obj is None:
            raise ModelResponseError(
                "structured output was valid JSON but not an object"
            )
        return StructuredResult(
            data=obj,
            raw_content=raw,
            model=_opt_str(data.get("model")),
            usage=_parse_usage(data.get("usage")),
            finish_reason=_opt_str(choice.get("finish_reason")),
        )

    async def tools(
        self,
        messages: Sequence[Message],
        *,
        tools: Sequence[ToolDefinition],
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> ToolCallResult:
        """See :meth:`grail.models.gateway.ModelGateway.tools`."""
        payload = self._base_payload(messages, temperature, max_tokens)
        payload["tools"] = [_tool_payload(tool) for tool in tools]
        data = await self._post(payload)
        choice = self._first_choice(data)
        message = self._choice_message(choice)
        return ToolCallResult(
            content=_as_str(message.get("content")),
            tool_calls=tuple(
                _parse_tool_call(raw) for raw in _as_list(message.get("tool_calls"))
            ),
            model=_opt_str(data.get("model")),
            usage=_parse_usage(data.get("usage")),
            finish_reason=_opt_str(choice.get("finish_reason")),
        )

    # -- Internals --------------------------------------------------------

    def _base_payload(
        self,
        messages: Sequence[Message],
        temperature: float | None,
        max_tokens: int | None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self._model,
            "messages": [_message_payload(m) for m in messages],
        }
        if temperature is not None:
            payload["temperature"] = temperature
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        return payload

    async def _post(self, payload: dict[str, Any]) -> dict[str, Any]:
        try:
            response = await self._client.post(_CHAT_COMPLETIONS_PATH, json=payload)
        except httpx.TimeoutException as err:
            raise ModelTimeoutError(f"model request timed out: {err}") from err
        except httpx.HTTPError as err:
            raise ModelRequestError(f"model request failed: {err}") from err

        if response.status_code >= 400:
            raise ModelRequestError(
                f"model returned HTTP {response.status_code}: {response.text}",
                status_code=response.status_code,
            )
        try:
            body = response.json()
        except json.JSONDecodeError as err:
            raise ModelResponseError(f"response body was not JSON: {err}") from err
        data = _as_dict(body)
        if data is None:
            raise ModelResponseError("response body was not a JSON object")
        return data

    @staticmethod
    def _first_choice(data: dict[str, Any]) -> dict[str, Any]:
        choices = _as_list(data.get("choices"))
        if not choices:
            raise ModelResponseError("response contained no choices")
        first = _as_dict(choices[0])
        if first is None:
            raise ModelResponseError("response choice was not an object")
        return first

    @staticmethod
    def _choice_message(choice: dict[str, Any]) -> dict[str, Any]:
        message = _as_dict(choice.get("message"))
        if message is None:
            raise ModelResponseError("response choice had no message object")
        return message


# -- Pure translation helpers (provider wire format <-> gateway types) -----


def _message_payload(message: Message) -> dict[str, Any]:
    payload: dict[str, Any] = {"role": message.role, "content": message.content}
    if message.tool_call_id is not None:
        payload["tool_call_id"] = message.tool_call_id
    if message.name is not None:
        payload["name"] = message.name
    return payload


def _tool_payload(tool: ToolDefinition) -> dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.parameters,
        },
    }


def _parse_tool_call(raw: Any) -> ToolCall:
    call = _as_dict(raw)
    if call is None:
        raise ModelResponseError("tool call was not an object")
    function = _as_dict(call.get("function"))
    if function is None:
        raise ModelResponseError("tool call had no function object")
    arguments = _parse_tool_arguments(function.get("arguments"))
    return ToolCall(
        id=_as_str(call.get("id")),
        name=_as_str(function.get("name")),
        arguments=arguments,
    )


def _parse_tool_arguments(raw: Any) -> dict[str, Any]:
    as_dict = _as_dict(raw)
    if as_dict is not None:
        return as_dict
    if isinstance(raw, str) and raw.strip():
        try:
            decoded = json.loads(raw)
        except json.JSONDecodeError as err:
            raise ModelResponseError(
                f"tool call arguments were not valid JSON: {err}"
            ) from err
        parsed = _as_dict(decoded)
        if parsed is None:
            raise ModelResponseError("tool call arguments were not an object")
        return parsed
    return {}


def _parse_usage(raw: Any) -> Usage | None:
    usage = _as_dict(raw)
    if usage is None:
        return None
    return Usage(
        prompt_tokens=_opt_int(usage.get("prompt_tokens")),
        completion_tokens=_opt_int(usage.get("completion_tokens")),
        total_tokens=_opt_int(usage.get("total_tokens")),
    )


def _as_dict(value: Any) -> dict[str, Any] | None:
    """Return ``value`` as a ``dict[str, Any]`` if it is a JSON object, else None.

    Keys from ``json.loads`` are always strings, so the cast is sound; routing
    every object through here also gives the strict type checker a single, fully
    known return type instead of ``dict[Unknown, Unknown]``.
    """
    if isinstance(value, dict):
        return cast("dict[str, Any]", value)
    return None


def _as_list(value: Any) -> list[Any]:
    if isinstance(value, list):
        return cast("list[Any]", value)
    return []


def _as_str(value: Any) -> str:
    return value if isinstance(value, str) else ""


def _opt_str(value: Any) -> str | None:
    return value if isinstance(value, str) else None


def _opt_int(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None
