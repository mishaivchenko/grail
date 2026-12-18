# ADR-0007: Model integration boundary — interpretation behind validation, never fact acquisition

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

ADR-0005 established that deterministic, source-specific adapters perform all marketplace
retrieval and that language models are never the retriever. This ADR draws the complementary
line: *given data a deterministic adapter already acquired*, what may a language model actually
do with it, and how far may its output be trusted?

The question is forced now because Grail's intelligence components — query expansion, product
identification from messy descriptions, deal assessment, summarization — are genuinely
model-shaped, and M1 feasibility work selected local backends (Qwen via Ollama) alongside remote
providers behind the gateway described in [docs/ARCHITECTURE.md](../ARCHITECTURE.md) §15. A
concrete finding from PR #41 sharpens the problem: **Ollama/Qwen does not hard-enforce a
requested output schema.** Structured generation is a request, not a guarantee; the model can
emit well-formed JSON that violates the schema, or malformed output entirely. §15.2 already warns
that the system must not assume every local model supports reliable structured output or tool
calling.

Without an explicit boundary, two failure modes creep in: (1) the model is quietly promoted from
*interpreter* to *fact acquirer* — asked to supply or "confirm" a price, availability, or listing
identity it was never given — reintroducing exactly the staleness and hallucination ADR-0005
rejected; and (2) raw structured output is trusted as schema-conformant and flows downstream
unvalidated, corrupting typed contracts. This ADR fixes the trust boundary so both are
structurally prevented, not merely discouraged by prompt wording.

## Decision drivers

- The Deterministic-First principle: use models only for genuine ambiguity, never for facts that
  deterministic code can establish or verify (ARCHITECTURE §3.2).
- Verifiable listing facts — price, availability, identity, observation time — must originate from
  a real fetch, per ADR-0005; the model must never be their source or their verifier.
- Local backends do not reliably enforce schemas (PR #41); structured output is untrusted until
  validated.
- Provider independence and a clean trust boundary: external and model-produced content is
  untrusted data, not instructions (prompt-injection posture).
- Side effects and tool execution must stay under deterministic control for reproducibility,
  budgets, and auditability (ARCHITECTURE §15.4).

## Considered alternatives

### A. Model interprets already-acquired data behind validation; deterministic code owns facts, tool execution, and side effects (chosen)

The model operates only over data a deterministic adapter already acquired. Its permitted work is
interpretation: classification, extraction into a target schema, ranking, summarization, and
*proposing* tool calls. Every structured output crosses an explicit application-layer validation
gate before it is trusted. Deterministic code — not the model — executes any proposed tool call
and performs any side effect. All backends sit behind the ModelGateway.

### B. Model-as-fact-acquirer

Let the model supply or confirm listing facts (price, availability, identity) when adapters are
incomplete, or let it "fill gaps." This reintroduces the structural staleness, unstable identity,
and absent real availability that ADR-0005 rejected, and blurs the trust boundary. Rejected.

### C. Trust raw structured output

Treat the model's JSON as schema-conformant because a schema was requested in the prompt. PR #41
shows local backends do not hard-enforce schemas, so this silently admits malformed or
non-conformant data into typed contracts. Rejected.

## Decision

A language model **MAY**, over data a deterministic adapter has **already acquired**:

- classify it,
- extract it into a target schema,
- rank it,
- summarize it, and
- **propose** tool calls.

A language model **MUST NOT**:

- acquire or verify listing facts — price, availability, or identity — which are the exclusive
  responsibility of deterministic adapters per ADR-0005;
- execute side effects or execute its own proposed tool calls; or
- be trusted for schema conformance of its output.

Two obligations fall on deterministic code:

1. **Validation obligation (application layer):** every structured model output is validated
   against its contract before it is trusted or persisted. The backend is not assumed to enforce
   the schema (Ollama/Qwen does not — PR #41); validation failure is an explicit, handled outcome,
   not an exception swallowed downstream.
2. **Execution obligation (deterministic code):** proposed tool calls are executed by
   deterministic code, which owns side effects, budgets, and auditing. The model proposes; the
   application disposes.

All backends — local (Qwen/Ollama) and remote — remain behind the **ModelGateway**
(ARCHITECTURE §15.1), keeping the model's role independently replaceable and testable.

## Rationale

This boundary is the interpretation-side mirror of ADR-0005's retrieval-side rule. Facts stay
deterministic because facts must be verifiable; interpretation goes to the model because
interpretation is where genuine ambiguity lives. Routing both obligations — validation and tool
execution — through deterministic code means a weaker or swapped backend cannot widen the trust
surface: the worst a misbehaving model can do is produce output that fails validation or a tool
call that is never executed. That property is exactly what makes local, schema-unreliable models
(PR #41) usable without risking typed contracts or live-source integrity. Keeping every backend
behind the ModelGateway preserves provider independence and keeps model output on the
untrusted-data side of the trust boundary.

## Positive consequences

- Verifiable facts remain deterministic and fresh; the model cannot stale or hallucinate price,
  availability, or identity.
- Schema-unreliable local backends (Qwen/Ollama) are safe to use, because conformance is enforced
  by the application layer, not assumed from the model.
- Side effects and tool execution stay reproducible, budgetable, and auditable under deterministic
  control.
- The model's role is narrow, replaceable, and testable behind the gateway; provider swaps do not
  change the trust boundary.

## Negative consequences

- Every intelligence path must carry an explicit validation gate and a deterministic executor for
  proposed tool calls — more plumbing than trusting raw output. Mitigated by making validation a
  shared, reusable boundary at the gateway seam rather than per-call ad hoc code.
- Validation failures and malformed structured output are an expected, recurring case that must be
  handled (retry, repair, or fail explicitly), not an edge case. Mitigated by treating validation
  failure as a first-class execution outcome.

## Validation

Review confirms no intelligence component sources or verifies a listing fact from the model, and
that no model-proposed tool call is executed by the model itself. Contract tests feed deliberately
non-conformant and malformed structured output (the PR #41 failure shape) through the application
validation gate and assert it is rejected as an explicit outcome rather than silently trusted.

## Reconsideration criteria

If a backend is adopted that *provably* hard-enforces schemas end to end, the validation
obligation may be relaxed for that backend specifically — but never the rule that facts and side
effects stay deterministic. The fact-acquisition and tool-execution prohibitions are not subject
to reconsideration while ADR-0005 stands.

## References

- [ADR-0005](0005-marketplace-data-acquisition.md) — deterministic adapters acquire and verify
  listing facts; models never retrieve
- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §15 Model Integration (gateway, providers,
  routing, budgets, fallback), §3.2 Deterministic First
- Issue #34 — this ADR (model integration boundary)
- Issues #27, #28, #29 — model gateway and intelligence integration work
- PR #41 — finding: Ollama/Qwen does not hard-enforce requested output schema
