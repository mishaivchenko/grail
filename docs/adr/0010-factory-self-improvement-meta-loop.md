# ADR-0010: Factory self-improvement meta-loop — human-gated authority

- **Status:** Accepted
- **Date:** 2026-12-19

## Context

[ADR-0006](0006-autonomous-development-factory.md) established the autonomous development
factory and its authority boundaries, and **deferred self-modification** (change class F —
the factory changing its own code) "until the governed loop is proven." The T1 pilot has
since produced governed runs (see the factory repository's run history), so the deferral's
precondition is being met.

We now want the factory to **improve itself in parallel with building the product** (M3
onward): each issue cycle should end by asking whether the factory could be improved in the
area that issue exercised, and whether such a change would fix problems or introduce new
ones. The full design is recorded in
[`docs/superpowers/specs/2026-12-19-factory-coevolution-m3-design.md`](../superpowers/specs/2026-12-19-factory-coevolution-m3-design.md)
(tracking issue #78).

This ADR revisits **only** ADR-0006's deferral of class-F self-modification and authorizes a
bounded mechanism for it. ADR-0006 otherwise remains in force; this is an extension, not a
supersession.

## Decision drivers

- **Co-evolution value:** the factory and the product improve together, using the factory's
  own runs as the signal for where it falls short.
- **Safety first (ADR-0006 posture):** no reward-hacking, no unbounded expansion of the
  factory's authority; the class-G protected set (`agent-verify.sh`, CI config, lint/type
  config, acceptance criteria) stays always-human.
- **Keep the factory simple / not overloaded:** the mechanism must add minimal cost and
  default to proposing nothing.
- **Traceability:** every factory self-change is an issue → reviewed PR, like product work.

## Considered alternatives

### A. Human-only factory improvement
Improvements are authored entirely by the human, informed by run telemetry. Safe but slow;
no autonomy, and the factory never surfaces its own gaps.

### B. Governed meta-loop (chosen)
The factory proposes self-improvements via a read-only **Retro step** at the end of each
cycle; proposals become draft issues; **all factory self-changes are human-merged**.

### C. Autonomous self-improving loop
The factory selects, implements, and merges its own improvements, auto-widening authority as
metrics accumulate. Rejected: it directly contradicts ADR-0006's safety posture and
automates the most dangerous capability (self-modifying its own risk policy).

## Decision

Adopt **Variant B**. The factory **may** propose changes to itself (class F) through a
**Retro step** — a single, read-only agent invocation at the end of each issue cycle (after
merge or withhold). Its authority is strictly bounded:

- **Retro may propose** changes to: role prompts, policy constants, model routing, the
  verification gate, and non-authority factory code.
- **Retro may NOT propose** auto-widening the factory's own merge authority or risk policy
  without an explicit human amendment to this ADR; the class-G protected set remains
  always-human.
- **Retro is read-only.** It writes no code and merges nothing. Its only side effect is
  filing a draft issue in the factory repository labelled `factory-proposal` + `needs-triage`
  (deduplicated against open proposals), and only when a concrete run signal warrants it
  (default outcome: no change).
- **All factory self-changes are human-merged.** Accepted proposals flow through the normal
  governed pipeline (groom → write → review → CI), and the human performs the merge. Factory
  self-PRs are never auto-merged.

## Rationale

Variant B delivers genuine co-evolution while keeping the human merge gate that ADR-0006
relies on for safety. Routing proposals as first-class issues preserves traceability and lets
the factory's own pipeline implement them. Biasing Retro hard toward "no change" and
deduplicating proposals keeps the factory from overloading the human with noise.

## Positive consequences

- The factory's real failures (retries, review rework, gate misses) become structured
  improvement proposals instead of being lost.
- Self-modification is unlocked without weakening the merge gate or the class-G protections.
- Each improvement is reviewable and revertable like any product change.

## Negative consequences

- **Bootstrapping risk:** a bad self-change could degrade the tool mid-work. Mitigation:
  self-changes are a separate queue, human-merged, applied between batches, with the factory
  version pinned per batch.
- **Signal/noise:** over-proposing erodes trust. Mitigation: Retro defaults to no change,
  requires a concrete telemetry signal, and deduplicates.
- **Attribution error:** the fault may be a bad issue, not the factory. Mitigation: Retro
  must classify root cause (issue / factory / task-difficulty); only `factory` yields a
  proposal.
- **Retro cannot prove safety:** it hypothesises. Mitigation: real safety comes from the
  factory's own tests, human review, and the authority bounds above.

## Validation

- Per-cycle run-journal metrics (prerequisite F2) track whether accepted proposals reduce
  retries, review rework, and gate misses over time.
- Every factory self-PR must pass the factory's own CI and human review before merge.
- A proposal that would touch class-G or merge authority must be rejected by the Retro
  constraints and, if genuinely needed, handled by a human amendment to this ADR.

## Reconsideration criteria

- Proposal noise overwhelms triage despite the no-change bias and dedup.
- A self-change causes a regression that reaches a product PR.
- The human merge gate becomes the bottleneck and a case emerges for narrowly widening
  autonomy — which would require amending this ADR, not working around it.

## References

- [ADR-0006](0006-autonomous-development-factory.md) — autonomous development factory
  (authority boundaries; deferred self-modification, revisited here).
- Design spec: [`docs/superpowers/specs/2026-12-19-factory-coevolution-m3-design.md`](../superpowers/specs/2026-12-19-factory-coevolution-m3-design.md).
- Tracking issue #78; prerequisites F1 (verify-gate hardening), F2 (run-journal), F4 (Retro step).
- `DOCUMENTATION_AUDIT.md §DOC-012` — auto-merge wording reconciliation in AGENTS.md / CONTRIBUTING.md.
