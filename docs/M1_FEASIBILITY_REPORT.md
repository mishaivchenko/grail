# M1 Technical Feasibility Report

| Metadata | Value |
| --- | --- |
| Issue | [#35](https://github.com/mishaivchenko/grail/issues/35) — Document technical risks and mitigation strategies (M1-14) |
| Milestone | M1 — Feasibility and Technical Research |
| Satisfies | [ROADMAP §6](ROADMAP.md#6-m1--feasibility-and-technical-research) deliverable: "a technical feasibility report and evidence-supported architectural decisions" |
| Risk section | [M1 Risk Register](research/m1-risk-register.md) (linked below) |

## Purpose

This report consolidates the outcome of M1 — "validate the assumptions that present the greatest
technical and operational risks" — into one place: what was validated, which decisions were
accepted, and where risk remains. It is a summary over the M1 spikes, research notes, and ADRs; each
claim links to its evidence. Per [docs/README.md](README.md), the
[ADR index](adr/README.md#index) owns decision status — this report references it and does not
restate it.

## Verdict

M1's central question — is there a permitted way to acquire listing facts, and does the local-model
and execution stack hold up — is answered **yes, with accepted conditions**. At least one viable
initial data source (OLX) is identified via a permitted path; the model gateway and durable-execution
approach are validated or decided; and the agent-framework direction is set. The M1 acceptance
criteria ([ROADMAP §6](ROADMAP.md#6-m1--feasibility-and-technical-research)) are met, with the OLX
ToS risk and the broader-scale unknowns carried forward explicitly in the risk register.

## What was validated

Evidence is labelled by claim type per [docs/README.md](README.md).

- **OLX retrieval — Implemented (seed adapter) + Accepted design (access path).** A single
  unauthenticated HTTPS GET of a robots-permitted listing page yields a stable identifier, price +
  currency, and an availability signal via embedded JSON-LD. A production-quality seed adapter
  (`src/grail/adapters/olx/`) enforces the robots posture in code. Stable identity is
  `(source, decimal sku)` with the removed-page identity bug fixed (#26). Evidence:
  spike [0001](spikes/0001-olx-retrieval-feasibility.md). OLX was chosen over Shafa, eBay, UA retail
  feeds, and the blocked C2C set: [source-capability-matrix.md](research/source-capability-matrix.md),
  [alternative-sources.md](research/alternative-sources.md),
  [shafa-access-methods.md](research/shafa-access-methods.md).
- **Model gateway — Implemented + validated against a live local model.** The
  provider-independent `grail.models.ModelGateway` and its `OpenAICompatibleGateway` adapter passed
  chat, structured output, and tool calling against Qwen3 4B on local Ollama at temperature 0, with
  usage reporting on every result. Structured output is reliable for simple schemas; the gateway
  does not hard-enforce schema and leaves validation + bounded retry to the application layer.
  Evidence: spike [0002](spikes/0002-model-gateway-qwen.md).
- **Durable-execution approach — Accepted design.** A hand-rolled durable `jobs` table on the
  existing PostgreSQL (`FOR UPDATE SKIP LOCKED`, transactional enqueue) is the chosen v1, with
  Procrastinate as a documented drop-in fallback; brokers and workflow engines are rejected for now
  with explicit upgrade triggers. This reinforces the Postgres-only persistence decision rather than
  reopening it. Evidence: research [0001](research/0001-durable-background-execution.md).
- **Agent-framework direction — Proposed / exploratory.** A thin validate-then-execute baseline over
  `ModelGateway` is the near-term agent shape; PydanticAI is not adopted as the provider boundary and
  is reconsidered at M6-01 as an orchestration layer above the gateway. The binding decision is
  M6-01's ADR, not this spike. Evidence: spike [0003](spikes/0003-agent-framework-comparison.md).

## Accepted decisions

These M1 decisions are **Accepted** in the [ADR index](adr/README.md#index), which owns their status
(this report does not restate it):

- [ADR-0005](adr/0005-marketplace-data-acquisition.md) — deterministic adapters acquire listing
  facts; a model is never the retriever.
- [ADR-0006](adr/0006-autonomous-development-factory.md) — autonomous development factory authority
  boundaries and merge governance.
- [ADR-0007](adr/0007-model-integration-boundary.md) — model integration boundary: interpretation
  behind validation, never fact acquisition.
- [ADR-0008](adr/0008-persistence-strategy-confirmed.md) — persistence strategy confirmed for M1
  (Postgres-only).
- [ADR-0009](adr/0009-initial-marketplace-integration.md) — initial marketplace integration: OLX via
  permitted public listing pages, ToS risk accepted.

## Risks

The M1 risks, their status, mitigations, and evidence traces live in the
**[M1 Risk Register](research/m1-risk-register.md)** — this report's risk section. The register
consolidates and expands [ARCHITECTURE.md §29](ARCHITECTURE.md#29-architectural-risks) /
[§30](ARCHITECTURE.md#30-open-architectural-questions) rather than duplicating them.

Headline status: the OLX ToS risk is **Accepted** (ADR-0009); availability-sold-state mapping,
anti-bot fragility at scale, broader structured-output reliability, and model cost are
**Monitoring**; product-identification reliability, prompt-injection / external-content trust, and
data retention/growth remain **Open** and are later-milestone work. Major unresolved risks are
surfaced as GitHub issues per [ROADMAP §6](ROADMAP.md#6-m1--feasibility-and-technical-research).

## Scope / limits

Per [ROADMAP §6 Out of Scope](ROADMAP.md#6-m1--feasibility-and-technical-research): this report does
not cover production marketplace integrations, a full agent implementation, complete orchestration
infrastructure, or large-scale collection. **Mitigating** the Open risks (building identification,
retention policies, the agent surface, routing/budgets) is out of scope here and belongs to later
milestones; M1 establishes the boundaries that make that work safe.

## References

- [M1 Risk Register](research/m1-risk-register.md).
- Spikes: [0001 OLX retrieval](spikes/0001-olx-retrieval-feasibility.md),
  [0002 model gateway / Qwen](spikes/0002-model-gateway-qwen.md),
  [0003 agent-framework comparison](spikes/0003-agent-framework-comparison.md).
- Research: [durable background execution](research/0001-durable-background-execution.md),
  [source-capability matrix](research/source-capability-matrix.md),
  [alternative sources](research/alternative-sources.md),
  [Shafa access methods](research/shafa-access-methods.md).
- [ADR index](adr/README.md#index) · [ARCHITECTURE.md](ARCHITECTURE.md) · [ROADMAP.md](ROADMAP.md).
