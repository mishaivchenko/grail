# M1 Risk Register

| Metadata | Value |
| --- | --- |
| Issue | [#35](https://github.com/mishaivchenko/grail/issues/35) — Document technical risks and mitigation strategies (M1-14) |
| Milestone | M1 — Feasibility and Technical Research |
| Role | The feasibility report's risk section — see [M1_FEASIBILITY_REPORT.md](../M1_FEASIBILITY_REPORT.md#risks) |
| Reconciles | [ARCHITECTURE.md §29](../ARCHITECTURE.md#29-architectural-risks) (risk/mitigation) and [§30](../ARCHITECTURE.md#30-open-architectural-questions) (open questions) |

## Purpose

This register consolidates the technical risks surfaced by M1 research into one traceable view:
each risk carries a current **status**, the mitigation or decision that addresses it, and a link to
the **evidence** (spike, research note, or ADR) behind that status. It expands the terse
[ARCHITECTURE.md §29](../ARCHITECTURE.md#29-architectural-risks) risk/mitigation table and the
[§30](../ARCHITECTURE.md#30-open-architectural-questions) open questions with M1 outcomes; it does
**not** contradict them. Where a risk is closed by an accepted decision, the decision's authority is
the ADR — this register links to it and does **not** restate ADR status. The
[ADR index](../adr/README.md#index) owns decision identifiers and status
([docs/README.md](../README.md)); this register is not a competing status registry.

## How to read a status

- **Accepted** — a known cost taken on deliberately via an ADR; not a problem to be solved, a
  trade made with eyes open.
- **Mitigated** — a concrete mechanism (code, design, or decision) now bounds the risk; residual
  exposure is understood and acceptable for the current milestone.
- **Monitoring** — the risk is characterised and bounded for now, but depends on conditions that
  must be watched (volume, scale, model behaviour) and may escalate.
- **Open** — not yet resolved; carried into a later milestone and, where major, surfaced as a
  GitHub issue per [ROADMAP §6](../ROADMAP.md#6-m1--feasibility-and-technical-research) acceptance.

Statuses here describe the **risk**, not the decisions — ADR lifecycle status lives in the
[ADR index](../adr/README.md#index).

## Register

### R1 — Marketplace access / ToS (OLX)

- **Description:** No permitted, maintainable buyer-side route to listing facts would invalidate the
  product shape. OLX pages are robots-permitted and expose stable JSON-LD, but OLX ToS prohibits
  automated aggregation, and anti-bot (DataDome) escalates with volume.
- **Status:** **Accepted** (ToS/aggregation risk) · **Monitoring** (anti-bot fragility at scale).
- **Mitigation / decision:** Proceed on the robots-permitted public-access path only (category +
  listing detail, never `*/search/` or `q=`), bounded volume, in-code robots guard and throttle;
  the ToS risk is accepted explicitly for the single-operator release. Conservative fallbacks (seek
  OLX written consent; reconsider the source mix) are held ready if access degrades.
- **Evidence:** [ADR-0009](../adr/0009-initial-marketplace-integration.md) ·
  spike [0001 — OLX retrieval feasibility](../spikes/0001-olx-retrieval-feasibility.md) ·
  [ADR-0005](../adr/0005-marketplace-data-acquisition.md) (failure classification) ·
  [source-capability-matrix.md](source-capability-matrix.md) ·
  [alternative-sources.md](alternative-sources.md) ·
  [shafa-access-methods.md](shafa-access-methods.md).
- **Trace to ARCHITECTURE:** §29 "Marketplace access is unreliable or restricted"; §30 "Which
  marketplace provides the most reliable permitted initial data access?" (answered: OLX).

### R2 — Availability-verification reliability

- **Description:** Stale or wrong availability signals undermine "verified opportunities". The
  active→sold (non-`InStock` `Offer`) transition has not been observed on real data; blocked access
  (403) must never be read as unavailability.
- **Status:** **Mitigated** (identity + active/removed signal) · **Monitoring** (sold-state mapping
  unconfirmed on live data).
- **Mitigation / decision:** Derive availability from **both** HTTP status and JSON-LD `Offer`;
  stable identity is `(source, decimal sku)` with the removed-page fallback base62-decoding the URL
  id (identity bug fixed, #26). Classify blocked access (403) as `UNKNOWN`, never `REMOVED`
  (ADR-0005 failure classification). Confirm the sold state by watching a real listing over time;
  freshness/final-verification policies are a later-milestone build.
- **Evidence:** spike [0001 §"Listing identity & availability"](../spikes/0001-olx-retrieval-feasibility.md#listing-identity--availability-m1-05--26)
  · [ADR-0005](../adr/0005-marketplace-data-acquisition.md).
- **Trace to ARCHITECTURE:** §29 "Stale recommendations"; relates to §30 freshness policies.

### R3 — Local model quality & unreliable structured output

- **Description:** A weak local model, or one whose structured output does not conform to schema,
  would make model-dependent features unreliable.
- **Status:** **Mitigated** for the validated scope; **Monitoring** for broader schemas.
- **Mitigation / decision:** The model **proposes behind a validation gate**; the application layer
  always validates and the gateway preserves `raw_content` for bounded retry — the backend never
  guarantees schema conformance. Qwen3 4B on local Ollama passed chat, structured output, and tool
  calling over the provider-independent gateway at temperature 0; broader schema stress-testing is
  deferred.
- **Evidence:** spike [0002 — model gateway validated against Qwen](../spikes/0002-model-gateway-qwen.md)
  · [ADR-0007](../adr/0007-model-integration-boundary.md).
- **Trace to ARCHITECTURE:** §29 "Poor local model quality"; §30 "What capabilities does the local
  model runtime expose?" and "How reliable are structured outputs?" (validated for simple schemas).

### R4 — Product-identification reliability

- **Description:** Over-confident or wrong product identification (and, downstream, fabricated market
  valuations) would mislead users.
- **Status:** **Open** (design accepted; capability not yet built or evaluated).
- **Tracking:** [#55](https://github.com/mishaivchenko/grail/issues/55) (milestone M6).
- **Mitigation / decision:** ADR-0007 fixes the boundary — interpretation sits **behind validation**
  and never acquires facts; uncertainty and evidence are preserved rather than collapsed. Building
  and evaluating identification (comparables, explicit confidence) is later-milestone work; M1 only
  establishes the boundary that makes it safe.
- **Evidence:** [ADR-0007](../adr/0007-model-integration-boundary.md).
- **Trace to ARCHITECTURE:** §29 "Unreliable product identification"; ROADMAP §30 "Poor product
  identification" and "Fabricated market valuations".

### R5 — Durable-execution complexity

- **Description:** Over-engineering the execution layer (brokers, a workflow engine) adds operational
  surface a single operator cannot sustain; under-building it loses jobs across restarts.
- **Status:** **Mitigated** (strategy chosen; infrastructure deferred by design).
- **Mitigation / decision:** Adopt a hand-rolled durable `jobs` table on the existing PostgreSQL
  (`FOR UPDATE SKIP LOCKED`), with transactional enqueue; Procrastinate is the documented
  drop-in fallback. Brokers (Redis/RabbitMQ) and workflow engines (Temporal/DBOS) are rejected for
  now with explicit upgrade triggers. This reinforces, not reopens, the Postgres-only persistence
  decision.
- **Evidence:** research [0001 — durable background execution](0001-durable-background-execution.md)
  · [ADR-0008](../adr/0008-persistence-strategy-confirmed.md).
- **Trace to ARCHITECTURE:** §29 "Overengineered workflow infrastructure" and "Duplicate
  processing"; §30 "What execution durability is required?" and "When would a dedicated workflow
  engine become justified?".

### R6 — Agent-framework coupling

- **Description:** Adopting an agent framework as the provider boundary would duplicate the
  provider-independent gateway and soften the ADR-0007 trust boundary (framework-executed tools).
- **Status:** **Mitigated** (spike recommendation) · **Open** (binding ADR is M6-01).
- **Mitigation / decision:** Do not adopt PydanticAI as the provider boundary; keep the thin
  validate-then-execute baseline over `ModelGateway` as the near-term agent shape. Reconsider
  PydanticAI at M6-01 scoped as an orchestration layer **above** the gateway. This is a
  Proposed/exploratory recommendation, not a stack decision.
- **Evidence:** spike [0003 — PydanticAI vs. a thin ModelGateway baseline](../spikes/0003-agent-framework-comparison.md)
  · [ADR-0007](../adr/0007-model-integration-boundary.md).
- **Trace to ARCHITECTURE:** §29 "Excessive framework coupling"; §30 "Is PydanticAI the most
  appropriate initial agent framework?" (answered: not as the provider boundary).

### R7 — Prompt injection / external-content trust

- **Description:** Listing text and other external content are untrusted; a model that can act on
  them could be steered into unintended tool use or fact fabrication.
- **Status:** **Open** (boundary designed; agent surface not yet built).
- **Tracking:** [#56](https://github.com/mishaivchenko/grail/issues/56) (milestone M6).
- **Mitigation / decision:** ADR-0007's trust boundary — the model proposes, deterministic code
  disposes, only allow-listed tools execute, and external content is validated, never trusted. The
  thin-baseline recommendation (R6) keeps tool execution in Grail's own code. No agent reads live
  external content in M1, so there is nothing to exploit yet; the trust boundary is the standing
  mitigation for when one does. An explicit external-content trust-boundary ADR is a named future
  decision (ARCHITECTURE §28).
- **Evidence:** [ADR-0007](../adr/0007-model-integration-boundary.md) ·
  spike [0003](../spikes/0003-agent-framework-comparison.md) (C3 tool restriction).
- **Trace to ARCHITECTURE:** §29 "Prompt injection" and "Unbounded agent execution"; §28 future
  "external-content trust boundaries" decision.

### R8 — Model / inference cost

- **Description:** Uncontrolled model usage would make operation uneconomic.
- **Status:** **Monitoring** (local-first keeps cost near zero now; routing/budgets not yet built).
- **Mitigation / decision:** Filter deterministically before invoking the model, reuse product
  knowledge, and route models deliberately. M1 runs a **local** Qwen with usage reporting flowing
  through every gateway result; gateway routing (§15.3), budgets (§15.4), and fallback (§15.5) are
  deliberate follow-ups, not built here.
- **Evidence:** spike [0002 §"Latency and usage"](../spikes/0002-model-gateway-qwen.md) (usage
  reporting present) · [ADR-0007](../adr/0007-model-integration-boundary.md).
- **Trace to ARCHITECTURE:** §29 "Excessive model costs"; §30 "How should model usage and execution
  cost be measured?".

### R9 — Data retention / growth

- **Description:** Accumulating raw source evidence and operational history grows unbounded without
  a retention policy, and accumulated product knowledge can be lost without backup.
- **Status:** **Open** (policy not yet defined).
- **Tracking:** [#57](https://github.com/mishaivchenko/grail/issues/57) (milestone M5).
- **Mitigation / decision:** Introduce measured retention policies and backup/restore procedures.
  The persistence decision (ADR-0008) keeps all state in one Postgres store, which makes retention
  and backup a single-store concern; the concrete policies are a later-milestone decision (named in
  ARCHITECTURE §30 and §28).
- **Evidence:** [ADR-0008](../adr/0008-persistence-strategy-confirmed.md) ·
  research [0001](0001-durable-background-execution.md) (partial index so completed rows stay cheap).
- **Trace to ARCHITECTURE:** §29 "Accumulating historical data"; §30 "How should raw source evidence
  be retained?" and "What retention policies are required?".

### R10 — Framework / dependency lock-in and module boundaries

- **Description:** Deep coupling to any framework, or weak module boundaries, would make the system
  hard to change and test.
- **Status:** **Mitigated** (standing architectural rule, reinforced by M1 choices).
- **Mitigation / decision:** Keep domain and application contracts framework-independent; the
  provider-independent `ModelGateway` and the decision not to adopt a framework as the provider
  boundary (R6) are concrete M1 applications of this rule.
- **Evidence:** spike [0003](../spikes/0003-agent-framework-comparison.md) ·
  spike [0002](../spikes/0002-model-gateway-qwen.md).
- **Trace to ARCHITECTURE:** §29 "Excessive framework coupling" and "Weak module boundaries";
  ROADMAP §30 "Dependency or framework lock-in".

## Risks not re-examined by M1

Several §29 risks (notification volume, weak personalization, local resource exhaustion /
concurrency, premature architecture complexity, project-scope expansion, development abandonment)
are **not** M1 subjects. They remain as recorded in
[ARCHITECTURE.md §29](../ARCHITECTURE.md#29-architectural-risks) and
[ROADMAP §30](../ROADMAP.md#30-risk-management); this register does not restate or re-status them.

## References

- [M1_FEASIBILITY_REPORT.md](../M1_FEASIBILITY_REPORT.md) — consolidates M1 outcomes; this register
  is its risk section.
- [ARCHITECTURE.md §29](../ARCHITECTURE.md#29-architectural-risks),
  [§30](../ARCHITECTURE.md#30-open-architectural-questions).
- [ROADMAP.md §6](../ROADMAP.md#6-m1--feasibility-and-technical-research),
  [§30](../ROADMAP.md#30-risk-management).
- [ADR index](../adr/README.md#index) — owns decision identifiers and status.
