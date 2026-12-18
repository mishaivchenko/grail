# Grail

**Find better things, not more things.**

A personal, self-hosted product discovery and deal intelligence platform for a single owner.
Grail aims to monitor marketplaces and surface a few useful, evidence-supported opportunities.

> **Current state: M0 application foundation.** The repository contains FastAPI, validated
> settings, `GET /health`, two smoke tests, and a CI workflow. Search, persistence, scheduling,
> marketplace integration, notifications, and AI remain planned. GitHub issues track acceptance.

[Documentation map](docs/README.md) · [Interactive overview](docs/diagrams/grail-overview.html) ·
[Local development](docs/DEVELOPMENT.md) · [Near-term plan](docs/ROADMAP.md#33-initial-execution-plan)

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git.

```bash
git clone https://github.com/mishaivchenko/grail.git
cd grail
uv sync --frozen
uv run uvicorn grail.interfaces.http.app:app --reload
```

In another terminal:

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

The endpoint checks process liveness. The generated API UI is at `http://localhost:8000/docs`.
No database or external credentials are required. See [development](docs/DEVELOPMENT.md).

## Verify changes

```bash
uv run bash scripts/agent-verify.sh
```

The aggregate runs in CI and covers documentation consistency, Ruff, Pyright, and pytest
when the tools are installed. For tests alone, run `uv run pytest`.

## Next delivery target

The [near-term sequence](docs/ROADMAP.md#33-initial-execution-plan) delivers a deterministic
monitor before introducing intelligence.

1. Prove a permitted, maintainable OLX retrieval method with stable identities, prices, and
   availability observations. If feasibility fails, revisit the product shape.
2. Build persistent search intentions, normalization, deduplication, observation history, and availability.
3. Schedule a single durable background loop and send new or meaningfully changed listings to Telegram.
4. Introduce bounded product identification, valuation, and deal assessment after the monitor works.

The full [product vision](docs/PRODUCT_VISION.md) covers personalized discovery, quality,
repairability, ownership costs, and evidence-based recommendations. Automated purchasing
and seller negotiation are outside the initial scope.

## Architecture at a glance

The accepted direction is a Python modular monolith with PostgreSQL. Modules expose public
application contracts and the domain remains independent of frameworks and providers.
The API, scheduler, and worker are logical roles. The first monitor combines scheduler and worker.
Deterministic adapters retrieve listing facts. Models interpret retrieved evidence within explicit
budgets and permissions. Observations, assessments, and unknowns remain distinct.

| State | Components |
| --- | --- |
| Configured | Python 3.13 development pin, uv, FastAPI, Pydantic settings, Uvicorn, pytest, HTTPX for tests, Ruff, Pyright, GitHub Actions workflow |
| Accepted design | PostgreSQL, SQLAlchemy 2.x, Alembic ([ADR-0003](docs/adr/0003-primary-persistence.md)) |
| Planned | Marketplace HTTP/browser adapters, model gateway, PydanticAI, structlog, OpenTelemetry, Testcontainers, Docker Compose |

Read the [architecture](docs/ARCHITECTURE.md), [invariants](docs/DOMAIN_MODEL.md#18-business-invariants),
and [ADR index](docs/adr/README.md#index) for full contracts. Installed dependencies are defined
by [pyproject.toml](pyproject.toml) and [uv.lock](uv.lock).

## Configuration

Settings load from environment variables and optional `.env`. All have development defaults.
See the [configuration reference](docs/DEVELOPMENT.md#configuration) for names, validation,
precedence, and current effects. Keep credentials out of commits.

## Documentation

The [documentation map](docs/README.md) routes readers by task. The [interactive overview](docs/diagrams/grail-overview.html)
shows delivery order and a stepped monitor flow. Markdown contains the complete contracts.
Project skills `doc-auditor`, `doc-compressor`, and `visual-explainer` support the
[documentation workflow](docs/DOCUMENTATION.md).

## Contributing

Follow [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md). Keep changes scoped,
reviewable, and traceable to issues. Significant architecture decisions require explicit approval.

## Current milestone

M0 establishes the engineering foundation. The local source contains its minimal application
and toolchain. M1–M13 describe future capability delivery.
