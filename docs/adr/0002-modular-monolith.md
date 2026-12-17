# ADR-0002: Modular monolith architecture

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

Grail is a single-owner, self-hosted platform spanning several business capabilities — buyer
context, search management, marketplace intelligence, product intelligence, deal intelligence,
discovery, recommendations, monitoring, feedback, and execution management. It must support an
interactive API, scheduled monitoring, and long-running background work that drives marketplaces
and language models.

The system is developed and operated by one engineer on self-hosted infrastructure. We must
choose an architectural style that keeps the domain well organized and the boundaries explicit,
without imposing distributed-systems overhead that a single operator cannot justify. This
decision concerns the overall structure; it does not fix the number of operating-system
processes.

## Decision drivers

- Clear ownership and explicit boundaries between business capabilities.
- Low operational burden for a single self-hosting operator.
- Ability to run interactive, scheduled, and background work without blocking HTTP requests.
- Transactional consistency and simple data access in the early product.
- A path to extract independent services later **if** measurements justify it.
- Support for future explicit agent orchestration within controlled execution boundaries.

## Considered alternatives

### Unstructured monolith

One codebase with no enforced internal boundaries. Fast to start, but business capabilities
quickly entangle, cross-cutting dependencies accumulate, and the domain becomes hard to reason
about and change safely. Rejected: it sacrifices the boundary clarity Grail needs.

### Modular monolith (chosen)

One codebase and one database, partitioned into logical modules with explicit public interfaces
and enforced dependency rules. The same codebase can run as multiple runtime roles (API,
Scheduler, Worker) sharing the database. Keeps boundaries explicit and operations simple while
leaving a clean seam for later extraction.

### Microservices

Independently deployed services with separate data stores. Provides independent scaling and
deployment but imposes network boundaries, distributed data consistency, service discovery,
and multiplied operational surface. Rejected for now: the costs are real and immediate while the
benefits are speculative for a single-operator product.

### Event-driven distributed architecture

Asynchronous services coordinated through a message broker. Powerful for large-scale, loosely
coupled systems, but adds a broker, delivery-semantics complexity, and distributed debugging.
Rejected for now: Grail achieves the asynchrony it needs with a PostgreSQL-backed job queue and
explicit workflows, without a distributed messaging substrate.

## Decision

Adopt a **modular monolith** with explicit module boundaries and enforced dependency rules,
deployable as multiple runtime roles (API, Scheduler, Worker) that share one codebase and one
PostgreSQL database.

## Rationale

A modular monolith gives Grail the boundary discipline of well-separated capabilities without the
operational cost of distribution. Dependencies flow in one direction (domain → application →
infrastructure/workflows/transport → composition root); modules communicate only through public
contracts; circular dependencies are prohibited; and no module mutates another's persistence
models. This keeps the domain independent and testable while a single operator runs the whole
system with ordinary tooling and transactional consistency.

**A modular monolith does not mean a single operating-system process.** The same codebase is
started under different entry points to fulfil different roles:

- **API** accepts commands and serves queries; it must not run long marketplace searches or AI
  research synchronously inside a request.
- **Scheduler** identifies due monitoring work and enqueues jobs; it does not execute searches or
  agents directly.
- **Worker** claims jobs and runs workflows that coordinate marketplaces and intelligence
  components, persisting progress durably.

Module ownership is maintained even though all roles share one database: each module owns its
tables and exposes behavior through application contracts. The architecture supports future agent
orchestration by keeping workflows explicit and application-controlled, with agents making bounded
decisions inside defined execution boundaries rather than steering control flow freely.

## Positive consequences

- Explicit boundaries and single-direction dependencies keep the domain coherent.
- Low operational overhead; transactional consistency in one database.
- Interactive, scheduled, and background workloads separated by role without a distributed
  substrate.
- A clean seam for extracting a service later if a measured need appears.

## Negative consequences

- Boundaries are enforced by convention, review, and tests — not by network separation — so they
  can erode without discipline.
- All roles share one database, coupling them at the data layer and at scaling limits.
- Independent scaling of a single capability is constrained until (and unless) it is extracted.

This architecture does **not** by itself guarantee scalability or maintainability; those depend
on continuously enforcing the dependency rules, keeping module interfaces public and narrow,
owning tables per module, and covering boundaries with tests. Enforcement is a standing
requirement, not a one-time setup.

## Validation

Confirm in early milestones that modules depend only on public contracts and that the domain
imports no infrastructure; keep this checkable through tests and review. Validate that API,
Scheduler, and Worker roles can run from one codebase against one database.

## Reconsideration criteria

Extract an independent service only when a concrete, measured need appears — for example a
capability requiring independent scaling or deployment cadence, an isolation or security boundary
that process separation cannot provide, resource contention in the shared database that tuning
cannot resolve, or team/organizational growth. Introduce distributed messaging only when the
PostgreSQL-backed queue and explicit workflows demonstrably no longer suffice.

## References

- [docs/ARCHITECTURE.md](../ARCHITECTURE.md)
- [docs/ROADMAP.md](../ROADMAP.md) — M0-05 (adopt modular monolith architecture)
- [ADR-0001](0001-primary-language.md)
