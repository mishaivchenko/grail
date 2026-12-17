# ADR-0001: Primary implementation language

- **Status:** Proposed
- **Date:** 2026-12-17

## Context

Grail is a personal, self-hosted, AI-powered product discovery and deal intelligence platform
built as a modular monolith. Its workload is dominated by I/O-bound orchestration: calling
marketplaces and research sources, driving a browser, invoking local and remote language models,
validating structured model output, and persisting results in PostgreSQL. A central product goal
is controlled agent orchestration with structured outputs and evaluation.

The primary developer is experienced in Java backend and distributed systems and is adopting a
new primary language for this project, partly as a deliberate learning objective. The two
realistic candidates are **Python** and **Rust**. This decision sets the default implementation
language for the application; it does not forbid isolated use of another language later if
measurements justify it.

## Decision drivers

- Maturity of the AI / LLM ecosystem: agent frameworks, model clients, structured output.
- Quality of model integration for both local and cloud providers.
- Evaluation tooling for agents and probabilistic outputs.
- HTTP and browser-automation libraries for marketplace access.
- Backend development productivity and iteration speed for a single developer.
- Static typing available to compensate for a dynamic language.
- Runtime performance, concurrency model, and memory consumption.
- Developer experience and the explicit learning objective.
- Long-term maintainability and deployment complexity.

## Considered alternatives

### Python

**Strengths.** The most mature ecosystem for exactly Grail's core domain: first-class model
provider SDKs (local and cloud), agent frameworks such as PydanticAI, Pydantic v2 for structured
output validation, and a growing set of evaluation tools. FastAPI, HTTPX, SQLAlchemy 2.x,
Alembic, and Playwright are mature and well understood. The workload is overwhelmingly I/O-bound,
which `async` Python handles well. Iteration is fast for a single developer, and static typing is
available through type annotations checked by Pyright.

**Weaknesses.** Slower raw runtime performance than Rust; dynamic typing by default, so contract
safety depends on discipline and tooling; historically awkward dependency and environment
management; the GIL limits CPU-bound parallelism within a single process.

### Rust

**Strengths.** Excellent runtime performance, low and predictable memory use, strong compile-time
guarantees via its ownership and type systems, and fearless concurrency. Attractive for
CPU-bound or latency-critical components.

**Weaknesses.** The AI/agent ecosystem — agent orchestration, structured output, provider
coverage, and evaluation tooling — is substantially less mature and moves faster in Python.
Higher implementation friction and slower iteration for a solo developer, especially while
simultaneously learning the language. Grail's bottleneck is external I/O and model latency, where
Rust's performance edge yields little benefit. Browser automation and some provider integrations
are less turnkey.

## Decision

Adopt **Python** as Grail's primary implementation language. The exact runtime version is
proposed as Python 3.13 but remains subject to dependency-compatibility validation during project
initialization.

## Rationale

Grail's value is in orchestration, intelligence, and evidence handling, not in raw compute. The
dominant costs are network and model latency, so a faster systems language would not materially
improve end-to-end performance, while it would slow development and reduce access to the exact
ecosystem Grail depends on most. Python's AI, agent, structured-output, and evaluation tooling
directly serve the product's core, and it matches the learning objective of building a modern
Python backend. Rust's genuine strengths do not address Grail's actual constraints today.

## Positive consequences

- Direct access to the most mature AI/agent/model/evaluation ecosystem.
- Fast iteration for a single developer; lower friction while learning.
- Strong, well-supported libraries across every layer Grail needs.
- Static type checking and runtime validation available to recover much of the safety a
  statically typed language would provide.

## Negative consequences

- Lower raw runtime performance and higher memory use than Rust.
- Type safety depends on tooling and discipline rather than the compiler.
- GIL constrains in-process CPU parallelism.
- Dependency management requires a disciplined tool.

These are mitigated by: strict static type checking (Pyright) and explicit typed contracts;
runtime validation of external and model-produced data (Pydantic v2); `async` I/O for the
I/O-bound majority of the workload; profiling before any performance work; isolating CPU-bound
or concurrency-heavy work into separate worker processes; and reproducible dependency management
locked with uv. Rust remains a future option for an isolated, measured, performance-critical
component — but a mixed-language architecture will not be introduced prematurely.

## Validation

Confirm during initialization (M0) that the proposed stack installs and runs on the chosen
Python version, that Pyright and Ruff operate in strict-enough configuration, and that a minimal
FastAPI application starts and serves a health endpoint. Revisit if later profiling shows a
genuine CPU-bound bottleneck that process isolation cannot address.

## Reconsideration criteria

- Profiling demonstrates a sustained CPU-bound bottleneck not solvable by worker isolation.
- A required capability becomes unavailable or unreliable in the Python ecosystem.
- Operational or memory constraints of the self-hosted target become untenable.

## References

- [docs/ARCHITECTURE.md](../ARCHITECTURE.md)
- [docs/ROADMAP.md](../ROADMAP.md) — M0-04 (select primary programming language)
- [ADR-0002](0002-modular-monolith.md)
