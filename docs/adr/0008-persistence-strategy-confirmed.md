# ADR-0008: Persistence strategy confirmed for M1

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

[ROADMAP §6](../ROADMAP.md) lists selecting a primary persistence strategy as an M1
feasibility decision (M1-11, issue
[#32](https://github.com/mishaivchenko/grail/issues/32)). In practice the choice was made
early: [ADR-0003](0003-primary-persistence.md) selected **PostgreSQL** as the single
primary store, and ROADMAP §33 already treats Postgres as the single primary store from
the start. The open question M1 had to settle was narrow: does M1 feasibility work — in
particular the durable background execution research (M1-10, issue
[#31](https://github.com/mishaivchenko/grail/issues/31)) — surface new evidence that
requires **revisiting** that decision, either by superseding ADR-0003 or by adding a
second store?

The durable-execution research note (`docs/research/0001-durable-background-execution.md`,
PR [#39](https://github.com/mishaivchenko/grail/pull/39)) surveyed the realistic
mechanisms for durable, scheduled, recoverable background execution against Grail's
single-operator, limited-hardware constraint. Its conclusion is a Postgres-native durable
jobs table claimed with `FOR UPDATE SKIP LOCKED` — no Redis, no message broker, no
separate workflow engine for v1 — because transactional enqueue (inserting the job row in
the same transaction as the domain write that causes it) is the key correctness property,
and a broker-backed queue breaks it by splitting execution state across two stores.

This ADR records the outcome of that review as an explicit, traceable decision. It does
**not** rewrite ADR-0003: that record is immutable and remains `Accepted`. This ADR
confirms it and captures one scaling nuance the research surfaced.

## Decision drivers

- Traceability: the M1 persistence decision must point to an `Accepted` ADR, per the
  issue [#32](https://github.com/mishaivchenko/grail/issues/32) acceptance criteria.
- Whether durable-execution findings constitute **new evidence** that would justify a
  superseding ADR or a second store.
- Preserving the single-store, single-operator operational posture (ADR-0003, ROADMAP
  §31 deferred-capability discipline).
- Keeping the database constant across the execution layer's growth from a single loop to
  lease-based concurrent claiming, with no migration.

## Considered alternatives

### Confirm ADR-0003 unchanged (chosen)

Reaffirm PostgreSQL as the single primary store. The durable-execution research
*reinforces* this choice rather than challenging it: the recommended jobs-table mechanism
is exactly the `SKIP LOCKED` pattern ADR-0003 was written around, and it adds no new
store. Nothing in M1 feasibility work contradicts ADR-0003's drivers or consequences.

### Supersede ADR-0003 with a revised persistence decision

Rejected: supersession requires new evidence that the original decision was wrong or
outbuilt its context. M1 produced none. Every durable-execution option that would change
the store (Redis/RabbitMQ brokers, a Temporal cluster) was rejected on the same grounds
ADR-0003 already states — a second stateful system with no demonstrated need, and the
loss of transactional enqueue.

### Add a second store now (broker or document/KV store)

Rejected for the same reasons ADR-0003 rejected a separate document/key-value store and
the research rejected broker-backed queues: added operational surface, split execution
state, and no demonstrated need for a single operator.

## Decision

The primary persistence strategy for M1 and beyond is **PostgreSQL as the single primary
store, per [ADR-0003](0003-primary-persistence.md), CONFIRMED and not revised.** Durable
background execution uses a **Postgres `FOR UPDATE SKIP LOCKED` jobs table** with no
Redis, broker, or separate workflow engine — which reinforces, rather than weakens, the
single-store decision. ADR-0003 remains `Accepted` and immutable; this ADR records the
M1 confirmation and closes issue [#32](https://github.com/mishaivchenko/grail/issues/32)
as already-decided.

## Rationale

The durable-execution survey is the one M1 workstream with a plausible claim on the
persistence decision, and it landed squarely inside ADR-0003's assumptions: a durable
jobs table on the existing Postgres, claimed with `SKIP LOCKED`, growing from a single
loop to lease-based concurrent claiming without an engine change. Because the chosen
mechanism introduces no new store and depends on Postgres semantics (row-level locking,
transactional enqueue in the same transaction as the domain write), it strengthens the
case for a single relational store. There is therefore no new evidence to justify
superseding ADR-0003, and the correct action is an explicit confirmation that keeps the
decision traceable.

## Positive consequences

- The M1 persistence decision is explicit and traceable to an `Accepted` ADR, satisfying
  issue [#32](https://github.com/mishaivchenko/grail/issues/32).
- The single-store, single-operator operational posture is preserved end to end: domain
  data and the durable job queue live in one Postgres instance with transactional enqueue.
- No migration and no second stateful system are introduced by M1 findings.

## Negative consequences

- Keeping domain data and the job queue in one Postgres instance couples them at the data
  layer — an accepted property (ADR-0003), mitigated by the scaling lever below.

## Nuance: queue on a dedicated Postgres instance is a scaling lever, not a store change

The durable-execution research records a specific upgrade trigger: **under measured DB
contention from the queue, move the queue to a dedicated PostgreSQL instance before
considering any non-Postgres option.** This is a horizontal scaling lever within the same
engine and persistence strategy — still Postgres, still `SKIP LOCKED`, still
transactional enqueue within each instance — not a change of store and not a supersession
of ADR-0003. It does not alter ADR-0003's reconsideration criteria, which remain as
written there.

## Validation

- The acceptance criteria of issue [#32](https://github.com/mishaivchenko/grail/issues/32)
  are met: the persistence decision is explicit, traceable to ADR-0003, and recorded here;
  the issue is closed as already-satisfied rather than superseding ADR-0003.
- Consistency with the execution design is confirmed against the durable-execution
  research note and [ARCHITECTURE §12](../ARCHITECTURE.md): a Postgres jobs table,
  `SKIP LOCKED` claiming, and transactional enqueue — no second store.

## Reconsideration criteria

This ADR records a confirmation; the live persistence decision and its reconsideration
criteria remain those of [ADR-0003](0003-primary-persistence.md). This confirmation would
itself warrant revisiting only if **new** evidence emerges that ADR-0003's own
reconsideration criteria are triggered — for example, a measured throughput ceiling that
Postgres provably cannot meet, which would require a superseding ADR and the
deferred-capability review in [ROADMAP §31](../ROADMAP.md). The queue-on-a-dedicated-
Postgres-instance scaling lever above is explicitly **not** such a trigger.

## References

- [ADR-0003](0003-primary-persistence.md) — Primary persistence (PostgreSQL, single store) — confirmed, not revised.
- [ADR-0002](0002-modular-monolith.md) — shared single database across roles.
- `docs/research/0001-durable-background-execution.md` — durable background execution research note (PR [#39](https://github.com/mishaivchenko/grail/pull/39)); concludes a Postgres `SKIP LOCKED` jobs table, no broker.
- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §11 Persistence, §12 Execution.
- [docs/ROADMAP.md](../ROADMAP.md) — §6 (M1-11), §31 (deferred capabilities), §33 (single primary store from the start).
- Issues: [#31](https://github.com/mishaivchenko/grail/issues/31) (M1-10, durable execution research), [#32](https://github.com/mishaivchenko/grail/issues/32) (M1-11, this persistence ADR).
