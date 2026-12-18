"""Tests for the OpenAI-compatible model gateway adapter.

Every test drives the adapter through an :class:`httpx.MockTransport`, so the
suite is fully deterministic and makes no network calls (ARCHITECTURE.md §19:
deterministic tests must not require live model providers).  Live validation of
a real Qwen model lives in docs/spikes/0002-model-gateway-qwen.md, never here.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from grail.models import (
    ChatResult,
    Message,
    ModelGateway,
    ModelRequestError,
    ModelResponseError,
    ModelTimeoutError,
    OpenAICompatibleGateway,
    StructuredResult,
    ToolCallResult,
    ToolDefinition,
)

Handler = Callable[[httpx.Request], httpx.Response]


def _gateway(
    handler: Handler, *, model: str = "qwen3:4b-instruct"
) -> OpenAICompatibleGateway:
    """Build a gateway whose transport is driven by ``handler``."""
    client = httpx.AsyncClient(
        base_url="http://test.local/v1",
        transport=httpx.MockTransport(handler),
    )
    return OpenAICompatibleGateway(base_url="http://unused", model=model, client=client)


def _chat_completion(
    *,
    content: str = "",
    tool_calls: list[dict[str, Any]] | None = None,
    usage: dict[str, int] | None = None,
    model: str = "qwen3:4b-instruct",
    finish_reason: str = "stop",
) -> dict[str, Any]:
    """Build a minimal OpenAI chat-completion response body."""
    message: dict[str, Any] = {"role": "assistant", "content": content}
    if tool_calls is not None:
        message["tool_calls"] = tool_calls
    body: dict[str, Any] = {
        "model": model,
        "choices": [{"index": 0, "message": message, "finish_reason": finish_reason}],
    }
    if usage is not None:
        body["usage"] = usage
    return body


def test_gateway_conforms_to_protocol() -> None:
    gateway = _gateway(lambda _req: httpx.Response(200, json=_chat_completion()))
    assert isinstance(gateway, ModelGateway)


# -- chat / text generation (#27) -----------------------------------------


@pytest.mark.anyio
async def test_chat_returns_content_model_and_usage() -> None:
    captured: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["url"] = str(request.url)
        captured["body"] = json.loads(request.content)
        return httpx.Response(
            200,
            json=_chat_completion(
                content="hello there",
                usage={"prompt_tokens": 7, "completion_tokens": 3, "total_tokens": 10},
            ),
        )

    async with _gateway(handler) as gateway:
        result = await gateway.chat(
            [Message(role="user", content="hi")],
            temperature=0.2,
            max_tokens=64,
        )

    assert isinstance(result, ChatResult)
    assert result.content == "hello there"
    assert result.model == "qwen3:4b-instruct"
    assert result.finish_reason == "stop"
    assert result.usage is not None
    assert result.usage.total_tokens == 10
    # Request translation: path, model, message mapping, and optional params.
    assert captured["url"].endswith("/v1/chat/completions")
    assert captured["body"]["model"] == "qwen3:4b-instruct"
    assert captured["body"]["messages"] == [{"role": "user", "content": "hi"}]
    assert captured["body"]["temperature"] == 0.2
    assert captured["body"]["max_tokens"] == 64


@pytest.mark.anyio
async def test_chat_omits_optional_params_when_not_given() -> None:
    captured: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(request.content)
        return httpx.Response(200, json=_chat_completion(content="ok"))

    async with _gateway(handler) as gateway:
        await gateway.chat([Message(role="user", content="hi")])

    assert "temperature" not in captured["body"]
    assert "max_tokens" not in captured["body"]


# -- structured output (#28) ----------------------------------------------


@pytest.mark.anyio
async def test_structured_parses_json_object() -> None:
    captured: dict[str, Any] = {}
    schema = {
        "type": "object",
        "properties": {"city": {"type": "string"}, "temp": {"type": "number"}},
        "required": ["city", "temp"],
    }

    def handler(request: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(request.content)
        raw = json.dumps({"city": "Berlin", "temp": 4.5})
        return httpx.Response(200, json=_chat_completion(content=raw))

    async with _gateway(handler) as gateway:
        result = await gateway.structured(
            [Message(role="user", content="weather?")], schema=schema
        )

    assert isinstance(result, StructuredResult)
    assert result.data == {"city": "Berlin", "temp": 4.5}
    assert json.loads(result.raw_content) == result.data
    # The schema is forwarded via response_format.json_schema.
    rf = captured["body"]["response_format"]
    assert rf["type"] == "json_schema"
    assert rf["json_schema"]["schema"] == schema


@pytest.mark.anyio
async def test_structured_raises_on_non_json_content() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_chat_completion(content="not json at all"))

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelResponseError):
            await gateway.structured(
                [Message(role="user", content="x")], schema={"type": "object"}
            )


@pytest.mark.anyio
async def test_structured_raises_when_json_is_not_object() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_chat_completion(content="[1, 2, 3]"))

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelResponseError):
            await gateway.structured(
                [Message(role="user", content="x")], schema={"type": "object"}
            )


# -- tool calling (#29) ---------------------------------------------------


@pytest.mark.anyio
async def test_tools_parses_tool_calls_with_string_arguments() -> None:
    captured: dict[str, Any] = {}
    tool = ToolDefinition(
        name="get_price",
        description="Look up a product price",
        parameters={
            "type": "object",
            "properties": {"sku": {"type": "string"}},
            "required": ["sku"],
        },
    )

    def handler(request: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(request.content)
        return httpx.Response(
            200,
            json=_chat_completion(
                content="",
                finish_reason="tool_calls",
                tool_calls=[
                    {
                        "id": "call_1",
                        "type": "function",
                        "function": {
                            "name": "get_price",
                            "arguments": json.dumps({"sku": "ABC-123"}),
                        },
                    }
                ],
            ),
        )

    async with _gateway(handler) as gateway:
        result = await gateway.tools(
            [Message(role="user", content="price of ABC-123?")], tools=[tool]
        )

    assert isinstance(result, ToolCallResult)
    assert len(result.tool_calls) == 1
    call = result.tool_calls[0]
    assert call.id == "call_1"
    assert call.name == "get_price"
    assert call.arguments == {"sku": "ABC-123"}
    assert result.finish_reason == "tool_calls"
    # Tool definitions are forwarded in OpenAI function-tool shape.
    sent = captured["body"]["tools"][0]
    assert sent["type"] == "function"
    assert sent["function"]["name"] == "get_price"
    assert sent["function"]["parameters"] == tool.parameters


@pytest.mark.anyio
async def test_tools_accepts_object_arguments() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json=_chat_completion(
                tool_calls=[
                    {
                        "id": "call_2",
                        "type": "function",
                        "function": {"name": "noop", "arguments": {"a": 1}},
                    }
                ],
            ),
        )

    async with _gateway(handler) as gateway:
        result = await gateway.tools(
            [Message(role="user", content="go")],
            tools=[ToolDefinition(name="noop")],
        )

    assert result.tool_calls[0].arguments == {"a": 1}


@pytest.mark.anyio
async def test_tools_returns_empty_when_model_answers_in_text() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_chat_completion(content="no tool needed"))

    async with _gateway(handler) as gateway:
        result = await gateway.tools(
            [Message(role="user", content="hi")],
            tools=[ToolDefinition(name="noop")],
        )

    assert result.tool_calls == ()
    assert result.content == "no tool needed"


@pytest.mark.anyio
async def test_tools_raises_on_unparseable_arguments() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json=_chat_completion(
                tool_calls=[
                    {
                        "id": "call_3",
                        "type": "function",
                        "function": {"name": "noop", "arguments": "{not json"},
                    }
                ],
            ),
        )

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelResponseError):
            await gateway.tools(
                [Message(role="user", content="go")],
                tools=[ToolDefinition(name="noop")],
            )


# -- error mapping --------------------------------------------------------


@pytest.mark.anyio
async def test_http_error_status_maps_to_request_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, text="boom")

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelRequestError) as exc_info:
            await gateway.chat([Message(role="user", content="hi")])

    assert exc_info.value.status_code == 500


@pytest.mark.anyio
async def test_timeout_maps_to_timeout_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelTimeoutError):
            await gateway.chat([Message(role="user", content="hi")])


@pytest.mark.anyio
async def test_transport_error_maps_to_request_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("refused", request=request)

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelRequestError):
            await gateway.chat([Message(role="user", content="hi")])


@pytest.mark.anyio
async def test_missing_choices_maps_to_response_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"model": "x", "choices": []})

    async with _gateway(handler) as gateway:
        with pytest.raises(ModelResponseError):
            await gateway.chat([Message(role="user", content="hi")])


@pytest.mark.anyio
async def test_api_key_sets_authorization_header() -> None:
    captured: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["auth"] = request.headers.get("Authorization")
        return httpx.Response(200, json=_chat_completion(content="ok"))

    client = httpx.AsyncClient(
        base_url="http://test.local/v1",
        headers={"Authorization": "Bearer secret-token"},
        transport=httpx.MockTransport(handler),
    )
    gateway = OpenAICompatibleGateway(
        base_url="http://unused", model="m", client=client
    )
    async with gateway:
        await gateway.chat([Message(role="user", content="hi")])

    assert captured["auth"] == "Bearer secret-token"
