#!/usr/bin/env python
"""Live smoke check for the model gateway against a real OpenAI-compatible model.

This exercises all three gateway capabilities (chat, structured output, tool
calling) against a *live* endpoint and prints the actual results, latency, and
usage.  It is intentionally NOT a pytest test: live model calls must never be
part of the deterministic CI suite (ARCHITECTURE.md §19).

Run against the local defaults (Ollama/Qwen)::

    uv run python scripts/smoke_model_gateway.py

Override via the same environment variables the application uses::

    GRAIL_MODEL_BASE_URL=http://127.0.0.1:11434/v1 \
    GRAIL_MODEL_ID=qwen3:4b-instruct \
    uv run python scripts/smoke_model_gateway.py

Exit code is non-zero if the endpoint is unreachable or a call fails hard.
"""

from __future__ import annotations

import asyncio
import json
import time
from typing import Any

from grail.config.settings import get_settings
from grail.models import (
    Message,
    ModelError,
    OpenAICompatibleGateway,
    ToolDefinition,
)


def _elapsed_ms(start: float) -> int:
    return round((time.perf_counter() - start) * 1000)


async def main() -> int:
    settings = get_settings()
    print(f"base_url = {settings.model_base_url}")
    print(f"model    = {settings.model_id}")
    print("-" * 60)

    gateway = OpenAICompatibleGateway(
        base_url=settings.model_base_url,
        model=settings.model_id,
        api_key=settings.model_api_key,
        timeout=120.0,
    )

    async with gateway:
        # 1. chat ----------------------------------------------------------
        start = time.perf_counter()
        try:
            chat = await gateway.chat(
                [Message(role="user", content="Reply with exactly: pong")],
                temperature=0.0,
            )
        except ModelError as err:
            print(f"chat FAILED: {err}")
            return 1
        print(f"[chat] {_elapsed_ms(start)} ms  usage={chat.usage}")
        print(f"       content={chat.content!r}")

        # 2. structured output --------------------------------------------
        schema: dict[str, Any] = {
            "type": "object",
            "properties": {
                "city": {"type": "string"},
                "country": {"type": "string"},
            },
            "required": ["city", "country"],
            "additionalProperties": False,
        }
        start = time.perf_counter()
        try:
            structured = await gateway.structured(
                [
                    Message(
                        role="user",
                        content=(
                            "Return JSON with the city and country of the Eiffel Tower."
                        ),
                    )
                ],
                schema=schema,
                temperature=0.0,
            )
        except ModelError as err:
            print(f"structured FAILED: {err}")
            return 1
        print(f"[structured] {_elapsed_ms(start)} ms  usage={structured.usage}")
        print(f"             data={json.dumps(structured.data)}")

        # 3. tool calling --------------------------------------------------
        tool = ToolDefinition(
            name="get_current_weather",
            description="Get the current weather for a location.",
            parameters={
                "type": "object",
                "properties": {"location": {"type": "string"}},
                "required": ["location"],
            },
        )
        start = time.perf_counter()
        try:
            tools_result = await gateway.tools(
                [
                    Message(
                        role="user",
                        content="What is the weather in Paris? Use the tool.",
                    )
                ],
                tools=[tool],
                temperature=0.0,
            )
        except ModelError as err:
            print(f"tools FAILED: {err}")
            return 1
        print(f"[tools] {_elapsed_ms(start)} ms  usage={tools_result.usage}")
        print(f"        finish_reason={tools_result.finish_reason}")
        for call in tools_result.tool_calls:
            print(f"        -> {call.name}({json.dumps(call.arguments)})")
        if not tools_result.tool_calls:
            print(f"        (no tool calls; text={tools_result.content!r})")

    print("-" * 60)
    print("smoke check complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
