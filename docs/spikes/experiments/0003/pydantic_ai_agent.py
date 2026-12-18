# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "pydantic-ai-slim>=0.0.1",
# ]
# ///
"""PydanticAI exercised offline with its own test models (spike 0003).

PydanticAI ships ``TestModel`` and ``FunctionModel`` precisely so agents can be
run without a live model or network. This script uses both to exercise the same
three capabilities as the baseline: typed structured output, tool restriction,
and a deterministic model double.

The dependency is declared *inline* (PEP 723 / ``uv`` script metadata above) so
it is installed into a throwaway environment for this one script only. It never
enters Grail's core dependencies. Run it with::

    uv run --no-project docs/spikes/experiments/0003/pydantic_ai_agent.py

Note: this script imports no ``grail`` code. That is the point — PydanticAI
owns its own agent loop and (for real models) its own provider stack, so it does
not run behind Grail's ``grail.models.ModelGateway``. See spike 0003 for the
consequence.
"""

from __future__ import annotations

from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart, ToolCallPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.models.test import TestModel


class City(BaseModel):
    """The typed output contract, enforced by PydanticAI itself."""

    city: str
    country: str


def structured_with_test_model() -> None:
    """TestModel auto-generates output conforming to the declared type."""
    agent = Agent(TestModel(), output_type=City)
    result = agent.run_sync("Where is the Eiffel Tower?")
    assert isinstance(result.output, City)
    print(f"[TestModel/structured] typed output -> {result.output!r}")


def structured_with_function_model() -> None:
    """FunctionModel returns a scripted, deterministic response."""

    def respond(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        return ModelResponse(
            parts=[TextPart(content='{"city": "Paris", "country": "France"}')]
        )

    agent = Agent(FunctionModel(respond), output_type=City)
    result = agent.run_sync("Where is the Eiffel Tower?")
    print(f"[FunctionModel/structured] typed output -> {result.output!r}")


def tool_restriction_with_function_model() -> None:
    """Only registered tools are offered; the framework runs the agent loop."""
    turns: list[int] = []

    def respond(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        # info.function_tools is exactly the registered allow-list.
        offered = [tool.name for tool in info.function_tools]
        if not turns:
            turns.append(1)
            assert offered == ["get_weather"], offered
            return ModelResponse(
                parts=[
                    ToolCallPart(tool_name="get_weather", args={"location": "Paris"})
                ]
            )
        return ModelResponse(parts=[TextPart(content="Weather retrieved.")])

    agent = Agent(FunctionModel(respond))

    @agent.tool_plain
    def get_weather(location: str) -> str:
        return f"sunny in {location}"

    result = agent.run_sync("What's the weather in Paris?")
    print(f"[FunctionModel/tools] offered=['get_weather'] -> {result.output!r}")


def main() -> None:
    structured_with_test_model()
    structured_with_function_model()
    tool_restriction_with_function_model()


if __name__ == "__main__":
    main()
