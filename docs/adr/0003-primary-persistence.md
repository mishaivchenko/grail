# ADR-0003: Primary persistence

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

Grail needs a persistent store for buyer profiles, search intentions, listings and their
historical observations, availability observations, assessments, recommendations, feedback, and
operational execution records. It runs self-hosted for a single primary user on limited hardware.

The deployment model (ADR-0002) runs the same codebase as multiple roles (API, Scheduler,
Worker) sharing one store, and the execution design places the durable job queue in that same
store. The first real release is a deterministic monitoring tool whose execution starts minimal —
a single background loop with a durable jobs table, no lease-based concurrent claiming — and is
expected to grow toward concurrent, lease-based claiming (`FOR UPDATE SKIP LOCKED`) as a second
worker becomes justified. The persistence choice must serve both the minimal start and that
growth without a disruptive migration.

## Decision drivers

- Transactional integrity for domain invariants (unique source listing identity, required
  currency, prevention of duplicate recommendation effects).
- Append-oriented historical observations with current-state projections.
- Flexible storage (JSONB) for category-specific product attributes, source-specific metadata,
  and later structured agent outputs — without abandoning relational modeling for core identity.
- A direct path to concurrent-safe job claiming (`SKIP LOCKED`) when a second worker is justified.
- Low operational burden for a single self-hosting operator.
- Migration cost and risk.
- Testability (isolated, reproducible database for integration tests).

## Considered alternatives

### PostgreSQL (chosen)

A single relational database with strong constraints, mature migrations (Alembic), JSONB for
flexible attributes, and row-level locking (`FOR UPDATE SKIP LOCKED`) for future concurrent job
claiming. One container under Docker Compose; Testcontainers for integration tests.

**Weaknesses.** Requires a running server (one container) rather than an embedded file; heavier
local and CI setup than an embedded engine.

### SQLite

Embedded, file-based, zero server, trivial backup, and the fastest possible local and test setup.
Entirely sufficient for one user's data volume.

**Weaknesses.** Single-writer concurrency and weaker JSON and locking semantics than Postgres.
The execution architecture is designed around Postgres; adopting SQLite now would force a
SQLite→Postgres migration precisely when scheduling and workers arrive — the least convenient
moment — and diverges from the rest of the architecture.

### Separate document or key-value store

Rejected: adds a second system and operational surface with no demonstrated need; a single
relational store with JSONB already covers the flexible-data cases.

## Decision

Adopt **PostgreSQL** as the single primary persistent store from the start. Use SQLAlchemy 2.x
for access and Alembic for migrations. Keep logical module ownership of tables even though all
roles share one database.

## Rationale

The whole execution and persistence design assumes Postgres semantics. Choosing it now keeps the
database constant across the project's growth from a single-loop executor to lease-based
concurrent claiming, avoiding a migration at the worst possible time. One container is a small,
already-planned operational cost. Relational constraints enforce domain invariants directly,
while JSONB covers genuinely variable data. The place to cut early complexity is the execution
layer (a single loop before a lease-based queue), not the database engine.

## Positive consequences

- One store with transactional consistency for all modules.
- Relational constraints enforce key invariants at the data layer.
- JSONB covers category-specific and source-specific variable data.
- A direct path to `SKIP LOCKED` concurrent claiming with no engine change.
- Reproducible integration tests via Testcontainers.

## Negative consequences

- A running database server (one container) instead of an embedded file; more setup for local
  development and CI than SQLite — mitigated by Docker Compose and Testcontainers.
- A single shared database couples the runtime roles at the data layer — an accepted property of
  the modular monolith (ADR-0002), revisited only if a measured need to extract a service appears.

## Validation

Confirm during M0/M2 that Postgres runs under Docker Compose, that Alembic migrations apply
cleanly, and that use-case and persistence integration tests run against an isolated Postgres via
Testcontainers.

## Reconsideration criteria

- The self-hosted target cannot reasonably run PostgreSQL.
- The product settles permanently on a single-loop executor with no concurrency needs **and** the
  single-user data footprint makes an embedded engine clearly preferable.

## References

- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §11 Persistence, §12 Execution
- [docs/ROADMAP.md](../ROADMAP.md) — M2 Search Management
- [ADR-0002](0002-modular-monolith.md) — shared single database across roles
