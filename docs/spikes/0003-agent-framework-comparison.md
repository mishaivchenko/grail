# Spike 0003 — PydanticAI vs. a thin ModelGateway baseline (M1-09)

- **Status:** Done — both approaches executed offline; recommendation recorded.
- **Related issues:** #30 (this spike); relates to #29 (tool calling) and the
  [ADR-0007](../adr/0007-model-integration-boundary.md) model-integration boundary.
- **Informs:** ROADMAP M6-01 (agent-framework selection) and the
  [ARCHITECTURE.md §30](../ARCHITECTURE.md#30-open-architectural-questions) open
  question *"Is PydanticAI the most appropriate initial agent framework?"*
- **Date:** 2026-12-18

## Purpose

The tech-stack table in [ARCHITECTURE.md](../ARCHITECTURE.md) lists PydanticAI as
the agent framework, but §30 leaves it an open question. This spike answers issue
#30: define comparison criteria, exercise PydanticAI **and** at least one
alternative in a minimal experiment, and record an evidence-supported
recommendation.

This is a **spike recommendation that informs the future ADR** — it is
*Proposed or exploratory* in the sense of [docs/README.md](../README.md). Selecting
the framework via ADR is **M6-01 and explicitly out of scope**; this note does not
write an ADR, implement a full agent, or change the tech-stack decision.

## Comparison criteria (issue #30)

The criteria are Grail's actual needs, anchored in
[ADR-0007](../adr/0007-model-integration-boundary.md) and
[ARCHITECTURE.md §15](../ARCHITECTURE.md#15-model-integration):

| # | Criterion | Why it matters here |
| - | --------- | ------------------- |
| C1 | **Typed I/O contracts** | Intelligence output must land in typed models the application owns, not loose dicts. |
| C2 | **Structured-output enforcement** | ADR-0007: the backend does **not** guarantee schema conformance (Qwen/Ollama, PR #41); the **application layer must still validate**. |
| C3 | **Tool restriction** | ADR-0007: the model **proposes**, deterministic code **disposes** — only allow-listed tools execute; the model never runs side effects. |
| C4 | **Model-provider flexibility** | Must work behind our provider-independent [ModelGateway](../../src/grail/models/gateway.py) over OpenAI-compatible endpoints, incl. **local Qwen/Ollama** (spike [0002](0002-model-gateway-qwen.md)). |
| C5 | **Testability with model doubles** | Deterministic tests must run offline with no live model (ARCHITECTURE.md §19). |

## Approaches exercised

Two approaches, both run **offline**, both producing real output recorded below.

- **A — PydanticAI** (adopt a framework). Exercised with its own `TestModel` and
  `FunctionModel`, which exist precisely for offline runs. Code:
  [`experiments/0003/pydantic_ai_agent.py`](experiments/0003/pydantic_ai_agent.py).
- **B — Thin ModelGateway baseline** (build the minimum ourselves). A plain typed
  function over Grail's existing `grail.models.ModelGateway` with manual
  structured-output validation and an explicit tool allow-list — the realistic
  build-vs-adopt baseline. Code:
  [`experiments/0003/baseline_gateway_agent.py`](experiments/0003/baseline_gateway_agent.py).

A third alternative (raw OpenAI-SDK tool-calling / LangGraph) was **not** run: the
baseline already represents the "build" end of the trade-off over our own gateway,
and a second heavyweight framework adds cost without new signal for this decision.

### Dependency isolation (keeps core clean)

`pydantic-ai-slim` is **not** a Grail dependency. The PydanticAI script declares it
**inline** (PEP 723 / `uv` script metadata) so it installs into a throwaway
environment for that one script only:

```bash
# PydanticAI (isolated inline dep; nothing added to pyproject):
uv run --no-project docs/spikes/experiments/0003/pydantic_ai_agent.py

# Baseline (core deps only, over the real ModelGateway):
uv run python docs/spikes/experiments/0003/baseline_gateway_agent.py
```

`pyproject.toml` `dependencies` were **not** touched; `uv run bash
scripts/agent-verify.sh` stays green (the experiment scripts live under `docs/` and
are outside the pyright `include = ["src"]` set, and pass `ruff format`/`ruff check`).

## What was executed vs. analyzed

| Item | Status |
| ---- | ------ |
| Baseline B — all three capabilities over the real `OpenAICompatibleGateway` via an `httpx.MockTransport` double | **Executed** (offline, deterministic) |
| PydanticAI A — structured output (`TestModel` + `FunctionModel`) and tool restriction (`FunctionModel`) | **Executed** (offline, `pydantic-ai-slim` 2.82.0, isolated) |
| PydanticAI A behind **our** `ModelGateway` | **Analyzed, not executed** — PydanticAI owns its own provider stack; it does not run behind `grail.models.ModelGateway` (see C4 below). No fabricated output. |
| Either approach against a **live** Qwen/Ollama model | **Not run here** — live-model validation is spike [0002](0002-model-gateway-qwen.md); CI must not call live models (ARCHITECTURE.md §19). |

### Recorded run output (real, offline)

Baseline B (`baseline_gateway_agent.py`):

```text
[structured/conforming] validated -> City(city='Paris', country='France')
[structured/malformed] rejected by app-layer gate (raw='{"city": "Paris"}') -> handled explicitly
[tools] proposed get_weather({"location": "Paris"}) -> sunny in Paris
```

PydanticAI A (`pydantic_ai_agent.py`):

```text
[TestModel/structured] typed output -> City(city='a', country='a')
[FunctionModel/structured] typed output -> City(city='Paris', country='France')
[FunctionModel/tools] offered=['get_weather'] -> 'Weather retrieved.'
```

(`TestModel` auto-fills a conforming instance — hence the placeholder `'a'` values;
`FunctionModel` returns scripted content.)

## Findings against the criteria

| Criterion | A — PydanticAI | B — ModelGateway baseline |
| --------- | -------------- | ------------------------- |
| **C1 Typed I/O** | Strong. `output_type=City` returns a validated pydantic instance from the agent loop. | Strong. `City.model_validate(result.data)` — we already use pydantic contracts. |
| **C2 Structured enforcement** | Framework validates/retries internally against `output_type`; **couples validation into the framework**, partly duplicating the app-layer gate ADR-0007 mandates. | Explicit app-layer gate, exactly ADR-0007's shape: conforming output validates; the PR #41 malformed shape (`{"city": "Paris"}`) is **rejected as a handled outcome**, not trusted. |
| **C3 Tool restriction** | `info.function_tools` is the registered allow-list; the framework runs the agent loop and executes the tool. Convenient, but **the framework executes the tool**, softening ADR-0007's "deterministic code disposes". | Allow-list is ours; the gateway only **reports** proposed calls, and our code decides whether/how to execute. Matches ADR-0007 directly. |
| **C4 Provider flexibility** | **Does not run behind our gateway.** For real models PydanticAI needs its own provider (`pydantic-ai-slim[openai]`, i.e. the `openai` SDK) — the import fails without it. It can point at Ollama's OpenAI endpoint itself, but that **bypasses `grail.models.ModelGateway`** and the §15 routing/budget/fallback seam. | **Is** the gateway path. Same `OpenAICompatibleGateway` already validated against local Qwen/Ollama in spike [0002](0002-model-gateway-qwen.md); provider swap = base_url/model/key only. |
| **C5 Testability** | Excellent out of the box: `TestModel`/`FunctionModel` give offline, deterministic runs with zero custom scaffolding. | Good: `httpx.MockTransport` doubles (same technique as [`tests/test_model_gateway.py`](../../tests/test_model_gateway.py)); scripting a response is a few lines we write. |

### Reading of the trade-off

- PydanticAI is **ergonomically ahead** on C1 and C5: typed outputs and
  first-class test models for near-zero cost. This is real signal in its favour.
- The baseline is **ahead on C2–C4**, which are the criteria ADR-0007 and §15
  make load-bearing for Grail: the app-layer validation gate, deterministic tool
  execution, and running behind the **one** provider-independent gateway seam that
  already covers local Qwen/Ollama. Adopting PydanticAI for real models means
  either routing it through its own provider stack (a **second** provider
  abstraction alongside `ModelGateway`) or wrapping our gateway as a custom
  PydanticAI model — extra coupling the §29 risk *"excessive framework coupling"*
  warns against.

## Recommendation (spike-level; informs M6-01 / the future ADR)

1. **Do not adopt PydanticAI as the provider boundary.** Grail's provider
   independence, local-Qwen path, and ADR-0007 trust boundary are already served
   by `grail.models.ModelGateway`. A framework must sit **above** that seam, never
   replace it. (Resolving the §30 question: PydanticAI is *not* the right
   **provider-integration** layer for Grail.)
2. **Keep the thin baseline as the near-term agent shape.** For the first agents,
   the explicit validate-then-execute loop over `ModelGateway` is small, matches
   ADR-0007 exactly, and needs no new runtime dependency. It is the lower-risk
   default while the agent surface is tiny.
3. **Reconsider PydanticAI at M6-01, scoped as an orchestration layer only**, once
   multi-step agent loops justify it — on the condition that it runs **over** our
   gateway (e.g. a custom PydanticAI model delegating to `ModelGateway`) so the
   provider boundary, budgets (§15.4), and the ADR-0007 gate stay owned by Grail.
   Its typed-output and test-model ergonomics (C1/C5) are the concrete upside to
   weigh then.

This is a **Proposed/exploratory** recommendation. It does not bind the stack; the
binding decision is M6-01's ADR.

## Scope / limits

- No live-model runs here (that is spike [0002](0002-model-gateway-qwen.md)); C2/C3
  behaviour was shown with deterministic doubles, which is sufficient to compare the
  **boundary ergonomics**, not model quality.
- `TestModel` placeholder values (`'a'`) are expected — it synthesizes a conforming
  instance, so it validates the *plumbing*, not model accuracy.
- Only one alternative was exercised; a full agent implementation and the framework
  ADR remain out of scope and are M6-01 follow-ups.
