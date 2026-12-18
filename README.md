# Grail

Grail is a personal, self-hosted, AI-powered product discovery and deal intelligence platform.
It helps a single owner discover, evaluate, and acquire high-quality products at exceptional
value by combining continuous marketplace monitoring, product research, evidence-based
assessments, and personalized recommendations.

Grail does not simply search for products. It develops an understanding of what makes a product
valuable to its owner, then watches the market on their behalf and surfaces a small number of
meaningful opportunities instead of unfiltered volume.

> **Status: Draft / pre-implementation.** The product and engineering direction are documented;
> the application has not yet been initialized. This repository currently contains the
> engineering foundation — documentation, architectural decisions, and contribution conventions.
> See [current milestone](#current-milestone).

## Problem

Discovering genuinely valuable products is slow manual work. Marketplaces are fragmented,
listings are inconsistent and often stale, search tools require you to already know what you
want, and mainstream recommendation systems optimize for engagement and conversion rather than
product quality, durability, and long-term ownership value. Grail is built for owners who care
about quality over quantity and value over headline price.

## What makes Grail different

- **Persistent search** — describe an intention once; Grail keeps searching until it is
  fulfilled, paused, or cancelled.
- **Personalized discovery** — recommendations reflect the owner's interests, constraints, and
  ownership philosophy, including products they would not have known to search for.
- **Product intelligence** — products are evaluated on specifications, materials, construction,
  durability, reputation, and repairability — not price alone.
- **Deal intelligence** — genuinely attractive opportunities are distinguished from ordinary
  discounts and inflated "sale" prices.
- **Verified availability** — observable availability is checked before an opportunity is
  presented.
- **Attention efficiency** — a few high-quality recommendations instead of an endless feed.

## Architecture at a glance

Grail is a **modular monolith**: one codebase with explicit module boundaries, deployable as
several runtime roles (API, Scheduler, Worker) that share a single PostgreSQL database.
Deterministic software owns scheduling, deduplication, monetary calculation, and state
transitions; language models are used only where ambiguity and interpretation genuinely require
them, always behind validation.

```mermaid
flowchart LR
    User[Owner]
    subgraph Grail
        API[API Process]
        Core[Domain and Application]
        Exec[Execution Runtime<br/>Scheduler and Workers]
        Intel[AI Intelligence]
        DB[(PostgreSQL)]
    end
    User --> API
    API --> Core
    Core --> DB
    Core --> Exec
    Exec --> DB
    Exec --> Intel
    Exec --> Markets[Marketplaces]
    Intel --> Models[Local and Cloud Models]
    Exec --> Notify[Notifications]
    Notify --> User
```

Authoritative detail lives in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md). The architecture
is intentionally progressive: distributed infrastructure is introduced only when measurements
justify it.

## Proposed technology stack

The stack is proposed in the architecture document and will be locked during project
initialization. Nothing below is installed yet.

| Concern | Proposed choice |
| --- | --- |
| Language / runtime | Python 3.13 (subject to compatibility validation) |
| Packaging | uv |
| API | FastAPI, Pydantic v2 |
| Configuration | pydantic-settings |
| Persistence | PostgreSQL, SQLAlchemy 2.x, Alembic |
| External I/O | HTTPX, Playwright |
| Agents / models | PydanticAI, provider adapters (local and cloud) |
| Observability | structlog, OpenTelemetry |
| Testing | pytest, Testcontainers |
| Quality | Ruff (format + lint), Pyright (types) |
| CI / deployment | GitHub Actions, Docker Compose |

See [ADR-0001](docs/adr/0001-primary-language.md) and
[ADR-0002](docs/adr/0002-modular-monolith.md) for the reasoning behind the two foundational
choices.

## Running the API

For the full clean-clone-to-running walkthrough (setup, run, test, and quality
checks), see [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md). The quick version:

```bash
# Start the development server on port 8000
uv run uvicorn grail.interfaces.http.app:app --reload

# Health check
curl http://localhost:8000/health
# → {"status":"ok"}
```

## Running the tests

```bash
uv run pytest -q
```

## Configuration

Configuration is loaded from environment variables at startup.  Copy
`.env.example` to `.env` and adjust values as needed; `.env` is git-ignored and
must never contain real secrets.

All variables use the `GRAIL_` prefix.

| Variable | Default | Allowed values | Purpose |
| --- | --- | --- | --- |
| `GRAIL_APP_NAME` | `Grail` | any string | Human-readable name shown in API docs |
| `GRAIL_ENVIRONMENT` | `development` | `development` \| `staging` \| `production` | Deployment environment |
| `GRAIL_LOG_LEVEL` | `INFO` | `DEBUG` \| `INFO` \| `WARNING` \| `ERROR` \| `CRITICAL` | Minimum log level |
| `GRAIL_DATABASE_URL` | *(unset)* | SQLAlchemy URL | PostgreSQL connection URL — required once persistence is introduced |

Invalid or missing required values cause an explicit validation error at startup
(see [docs/ARCHITECTURE.md §26.2](docs/ARCHITECTURE.md)).

## Capabilities

**Implemented:** `GET /health` — process liveness endpoint.

**Planned (see [`docs/ROADMAP.md`](docs/ROADMAP.md)):** persistent search management, a
deterministic search pipeline, marketplace integration, reliable background execution, an
intelligence layer with bounded agents, evidence-based product and deal assessment, autonomous
discovery, personalization, and external interfaces. These are delivered incrementally across
milestones M1–M13; nothing here should be read as currently available functionality.

## Development philosophy

- **Deterministic first.** Reach for language models only when deterministic software cannot do
  the job reliably.
- **Evidence-based intelligence.** AI conclusions must reference evidence and stay
  distinguishable from observed facts; "unknown" is a valid answer.
- **Human-controlled autonomy.** Agents act only within explicit, bounded authority.
- **Progressive complexity.** Architecture follows demonstrated requirements, not speculation.
- **Incremental delivery through reviewed changes.** Grail grows through well-scoped GitHub
  issues, ADRs, tests, and pull requests — not one-shot generation.

## Documentation

| Document | Purpose |
| --- | --- |
| [docs/PRODUCT_VISION.md](docs/PRODUCT_VISION.md) | What Grail is, who it serves, and why |
| [docs/DOMAIN_MODEL.md](docs/DOMAIN_MODEL.md) | Ubiquitous language, bounded contexts, invariants |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | System architecture and technical decisions |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Milestones M0–M13 and sequencing |
| [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) | Local development workflow: setup, run, test, quality |
| [docs/UI_PROTOTYPE.md](docs/UI_PROTOTYPE.md) | Raw, exploratory UI direction: the two-surface interaction model |
| [docs/adr/](docs/adr/) | Architecture Decision Records and their lifecycle |
| [AGENTS.md](AGENTS.md) | Engineering contract for coding agents |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |

## Contributing

Grail is a long-term engineering project that evolves through reviewed, issue-traceable changes.
Before contributing, read [CONTRIBUTING.md](CONTRIBUTING.md); coding agents must additionally
follow [AGENTS.md](AGENTS.md). Significant architectural decisions are captured as
[ADRs](docs/adr/).

## Current milestone

**M0 — Engineering Foundation:** establish a minimal, reproducible, maintainable engineering
foundation (documentation, architectural decisions, Python toolchain, a minimal FastAPI
application, testing, and CI). No marketplace, agent, or background-worker functionality is in
scope for M0. Progress is tracked in GitHub issues under the M0 milestone.
