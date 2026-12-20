# Architecture Decision Records

This directory records Grail's significant architectural decisions as Architecture Decision
Records (ADRs). An ADR is a short, immutable-once-accepted document that captures one decision,
the context that forced it, the alternatives considered, and the consequences accepted.

## What an ADR is

An ADR documents a single architecturally significant decision and the reasoning behind it.
ADRs are additive history: once a decision is `Accepted`, its record is not rewritten. If the
decision later changes, a new ADR supersedes the old one. This preserves why the system is the
way it is, not just what it currently does.

## When an ADR is required

Write an ADR for decisions that are expensive to reverse or that shape the system broadly:

- Choice of language, framework, database, or other foundational technology.
- Module boundaries, dependency rules, or the overall architectural style.
- Persistence strategy, data ownership, or cross-module contracts.
- Introduction of a significant external dependency or integration pattern.
- Agent orchestration model, model-provider strategy, or agent authority and budgets.
- Anything that changes an accepted architectural decision.

## When an ADR is unnecessary

Do not write an ADR for routine implementation choices: local refactors, naming, test
structure, small dependency bumps, bug fixes, or anything easily reversed within a single
module. When in doubt, prefer a short ADR over an undocumented architectural change.

## Numbering and file naming

ADRs are numbered sequentially from `0001`, zero-padded to four digits, and never renumbered.
Files are named `NNNN-short-kebab-case-title.md` (for example `0001-primary-language.md`).
The number is permanent even if the ADR is later rejected or superseded.

## Statuses

- **Proposed** — written and under consideration; not yet binding.
- **Accepted** — the decision is in force and should be followed.
- **Rejected** — considered and explicitly not adopted; kept for the record.
- **Superseded** — previously accepted, now replaced by a later ADR (reference it).

## Lifecycle

1. A decision is identified (often via a `type:adr` issue or a spike's outcome).
2. An ADR is written with status `Proposed` and the next sequential number.
3. The decision is reviewed. On approval the status becomes `Accepted`; otherwise `Rejected`.
4. When an accepted decision is later changed, write a **new** ADR that supersedes it, set the
   new ADR to `Accepted`, and set the old ADR's status to `Superseded by ADR-NNNN`. Do not
   rewrite the superseded decision's body.

## Superseding an existing decision

Supersession is explicit and bidirectional: the new ADR names the ADR it supersedes in its
References; the superseded ADR's Status line points forward to the new ADR. The historical
record of the original decision stays intact.

## Relationship to architecture documentation

[docs/ARCHITECTURE.md](../ARCHITECTURE.md) describes the system as it is currently intended to
be built; ADRs explain **why** specific decisions were made and what was traded away. When an
ADR is accepted, update the architecture documentation to reflect the resulting design. If the
two ever disagree, that is a contradiction to surface and resolve, not to ignore.

## Template

Copy the block below into a new `NNNN-title.md` file.

```markdown
# ADR-NNNN: <Title>

- **Status:** Proposed
- **Date:** YYYY-MM-DD

## Context

What situation forces a decision? Constraints, requirements, and relevant facts.

## Decision drivers

The criteria that matter most for this decision.

## Considered alternatives

Each realistic option, with its strengths and weaknesses.

## Decision

The option chosen, stated plainly.

## Rationale

Why this option best satisfies the decision drivers.

## Positive consequences

What this decision makes easier or better.

## Negative consequences

Costs, risks, and limitations accepted — and how they are mitigated.

## Validation

How the decision will be checked against reality (measurements, experiments, review).

## Reconsideration criteria

Conditions under which this decision should be revisited.

## References

Related ADRs, issues, documents, and external sources.
```

## Index

| ADR | Title | Status |
| --- | --- | --- |
| [0001](0001-primary-language.md) | Primary implementation language | Accepted |
| [0002](0002-modular-monolith.md) | Modular monolith architecture | Accepted |
| [0003](0003-primary-persistence.md) | Primary persistence | Accepted |
| 0004 | Module dependency and boundary rules | _reserved — not yet written_ |
| [0005](0005-marketplace-data-acquisition.md) | Marketplace data acquisition — deterministic adapters, not model-as-retriever | Accepted |
| [0006](0006-autonomous-development-factory.md) | Autonomous development factory — authority boundaries and merge governance | Accepted |
| [0007](0007-model-integration-boundary.md) | Model integration boundary — interpretation behind validation, never fact acquisition | Accepted |
| [0008](0008-persistence-strategy-confirmed.md) | Persistence strategy confirmed for M1 | Accepted |
| [0009](0009-initial-marketplace-integration.md) | Initial marketplace integration — OLX via permitted public listing pages, ToS risk accepted | Accepted |
| [0010](0010-factory-self-improvement-meta-loop.md) | Factory self-improvement meta-loop — human-gated authority | Accepted |
