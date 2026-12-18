"""Baseline: a thin typed 'agent' over Grail's own ModelGateway (no framework).

This is the realistic build-vs-adopt baseline for spike 0003. It exercises the
same three capabilities a framework would give us — typed structured output,
tool restriction, and testability with a model double — using only
``grail.models`` plus the stdlib. No agent framework, no extra dependency.

It runs fully offline: the ModelGateway is driven through an
``httpx.MockTransport`` double (the same technique as ``tests/test_model_gateway``),
so no live model or network is needed.

Run from the repo root::

    uv run python docs/spikes/experiments/0003/baseline_gateway_agent.py
"""

from __future__ import annotations

import asyncio
import json
from collections.abc import Callable

import httpx
from pydantic import BaseModel, ValidationError

from grail.models import Message, OpenAICompatibleGateway, ToolDefinition


class City(BaseModel):
    """The typed contract the application validates model output against."""

    city: str
    country: str


# Only these tools may ever be executed. The model proposes; we dispose
# (ADR-0007: deterministic code owns tool execution). A proposal outside this
# allow-list is rejected before any side effect.
ALLOWED_TOOLS = {"get_weather"}


def _conforming_handler(req: httpx.Request) -> httpx.Response:
    """A model double that returns schema-conforming structured output."""
    return httpx.Response(
        200,
        json={
            "model": "double",
            "choices": [
                {
                    "index": 0,
                    "finish_reason": "stop",
                    "message": {
                        "role": "assistant",
                        "content": '{"city": "Paris", "country": "France"}',
                    },
                }
            ],
        },
    )


def _malformed_handler(req: httpx.Request) -> httpx.Response:
    """A model double that returns well-formed JSON violating the schema.

    This is the PR #41 failure shape: the backend does not hard-enforce the
    schema, so the application-layer validation gate must catch it.
    """
    return httpx.Response(
        200,
        json={
            "model": "double",
            "choices": [
                {
                    "index": 0,
                    "finish_reason": "stop",
                    "message": {
                        "role": "assistant",
                        "content": '{"city": "Paris"}',  # missing 'country'
                    },
                }
            ],
        },
    )


def _tool_handler(req: httpx.Request) -> httpx.Response:
    """A model double that proposes a single tool call."""
    return httpx.Response(
        200,
        json={
            "model": "double",
            "choices": [
                {
                    "index": 0,
                    "finish_reason": "tool_calls",
                    "message": {
                        "role": "assistant",
                        "content": "",
                        "tool_calls": [
                            {
                                "id": "call_1",
                                "type": "function",
                                "function": {
                                    "name": "get_weather",
                                    "arguments": '{"location": "Paris"}',
                                },
                            }
                        ],
                    },
                }
            ],
        },
    )


def _gateway(
    handler: Callable[[httpx.Request], httpx.Response],
) -> OpenAICompatibleGateway:
    client = httpx.AsyncClient(
        base_url="http://double.local/v1",
        transport=httpx.MockTransport(handler),
    )
    return OpenAICompatibleGateway(
        base_url="http://unused", model="double", client=client
    )


async def structured_conforming() -> None:
    """Structured output that validates against the typed contract."""
    gateway = _gateway(_conforming_handler)
    result = await gateway.structured(
        [Message(role="user", content="Where is the Eiffel Tower?")],
        schema=City.model_json_schema(),
    )
    # ADR-0007: the gateway does NOT enforce the schema; the app validates.
    city = City.model_validate(result.data)
    print(f"[structured/conforming] validated -> {city!r}")
    await gateway.aclose()


async def structured_malformed() -> None:
    """Schema-violating output is rejected as an explicit outcome, not trusted."""
    gateway = _gateway(_malformed_handler)
    result = await gateway.structured(
        [Message(role="user", content="Where is the Eiffel Tower?")],
        schema=City.model_json_schema(),
    )
    try:
        City.model_validate(result.data)
    except ValidationError:
        print(
            "[structured/malformed] rejected by app-layer gate "
            f"(raw={result.raw_content!r}) -> handled explicitly"
        )
    else:  # pragma: no cover - the double always returns non-conforming data
        raise AssertionError("non-conforming output was not rejected")
    await gateway.aclose()


async def tool_restriction() -> None:
    """Only an allow-listed tool may be executed; the app executes it."""
    gateway = _gateway(_tool_handler)
    result = await gateway.tools(
        [Message(role="user", content="What's the weather in Paris?")],
        tools=[
            ToolDefinition(
                name="get_weather",
                description="Look up current weather for a location.",
                parameters={
                    "type": "object",
                    "properties": {"location": {"type": "string"}},
                    "required": ["location"],
                },
            )
        ],
    )
    for call in result.tool_calls:
        if call.name not in ALLOWED_TOOLS:
            raise AssertionError(f"model proposed disallowed tool {call.name!r}")
        # Deterministic code executes the proposed call (ADR-0007).
        location = call.arguments.get("location", "")
        observed = f"sunny in {location}"
        print(
            f"[tools] proposed {call.name}({json.dumps(call.arguments)}) -> {observed}"
        )
    await gateway.aclose()


async def main() -> None:
    await structured_conforming()
    await structured_malformed()
    await tool_restriction()


if __name__ == "__main__":
    asyncio.run(main())
