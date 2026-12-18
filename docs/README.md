# Grail documentation

**Find the current contract, then follow the detail you need.**

[Interactive overview](diagrams/grail-overview.html) · [Run locally](DEVELOPMENT.md) ·
[Documentation audit](DOCUMENTATION_AUDIT.md)

The code includes a FastAPI health endpoint, an [OLX adapter](../src/grail/adapters/olx/README.md),
and a [model gateway](spikes/0002-model-gateway-qwen.md). Integrated marketplace monitoring
and intelligence workflows are planned. The [repository README](../README.md) summarizes
implemented capabilities.

## Choose a reading path

| Your task | Start here | Then read |
| --- | --- | --- |
| Understand the product | [Vision](PRODUCT_VISION.md#3-product-vision) | [Non-goals](PRODUCT_VISION.md#12-non-goals), [first monitor](ROADMAP.md#33-initial-execution-plan) |
| Run or change the code | [Development](DEVELOPMENT.md) | [Contributing](../CONTRIBUTING.md), [agent contract](../AGENTS.md) |
| Model a feature | [Domain vocabulary](DOMAIN_MODEL.md#4-ubiquitous-language) | [Invariants](DOMAIN_MODEL.md#18-business-invariants), [boundaries](ARCHITECTURE.md#10-dependency-rules) |
| Plan the next capability | [Near-term sequence](ROADMAP.md#33-initial-execution-plan) | [Milestone map](ROADMAP.md#3-roadmap-overview), [ADR index](adr/README.md#index) |
| Review M1 feasibility and risks | [M1 feasibility report](M1_FEASIBILITY_REPORT.md) | [M1 risk register](research/m1-risk-register.md), [ADR index](adr/README.md#index) |
| Explore the intended UI | [Prototype notes](UI_PROTOTYPE.md) | [Interactive mockup](prototypes/grail-workspace.html); demo data only |
| Maintain these docs | [Documentation workflow](DOCUMENTATION.md) | [Audit findings](DOCUMENTATION_AUDIT.md) |

## Know which kind of claim you are reading

- **Implemented:** supported by source code and relevant tests. Run commands come from
  [DEVELOPMENT.md](DEVELOPMENT.md); dependency versions come from `pyproject.toml` and `uv.lock`.
- **Accepted design:** an accepted ADR records a decision, not proof of implementation.
  PostgreSQL is accepted but not integrated.
- **Planned:** vision, domain model, architecture, and roadmap describe intended capabilities.
  The reduced first-monitor sequence in roadmap §33 takes precedence over its original outline.
- **Proposed or exploratory:** an unaccepted ADR or UI experiment. Neither grants authority
  nor changes the implementation contract.

Resolve conflicts using [AGENTS.md](../AGENTS.md#source-of-truth); surface disagreements
rather than silently choosing a new requirement. The [ADR index](adr/README.md#index) owns
decision IDs and status. Do not maintain another status registry in summaries.

## Find the authoritative document

| Document | Owns | Does not establish |
| --- | --- | --- |
| [PRODUCT_VISION.md](PRODUCT_VISION.md) | Audience, value, capabilities, non-goals, success criteria | Shipped functionality |
| [DOMAIN_MODEL.md](DOMAIN_MODEL.md) | Terms, conceptual lifecycles, invariants, temporal semantics | A database schema or class inventory |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Boundaries, target runtime, testing and operational design | Installed components |
| [ROADMAP.md](ROADMAP.md) | Capability sequencing and scope | GitHub issue completion or published release status |
| [DEVELOPMENT.md](DEVELOPMENT.md) | Current setup, settings, commands, troubleshooting | Production deployment instructions |
| [ADR index](adr/README.md#index) | Decisions, status, lifecycle, canonical template | Acceptance of proposed records |
| [AGENTS.md](../AGENTS.md) | Coding-agent contract and authority | Product-runtime agent permissions |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Contribution workflow and review | Permission to merge without review |

## Read visually or as text

Open [grail-overview.html](diagrams/grail-overview.html) in a browser for the interactive
delivery map and stepped monitor flow. GitHub may display HTML source instead of running it;
download/open the file locally. It is a derived overview, not a replacement specification.

Agents can start with this Markdown index, follow section links, and read relevant invariants
without executing JavaScript. All essential claims and unresolved decisions remain in Markdown.
The application also exposes `/openapi.json` while running; no production API beyond the
current health endpoint should be inferred from architecture diagrams.
