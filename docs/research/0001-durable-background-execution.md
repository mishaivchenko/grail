# Research: Durable background execution options

- **Status:** Complete
- **Date:** 2026-12-18
- **Issue:** [#31](https://github.com/mishaivchenko/grail/issues/31) (M1-10, `type:spike`, `area:execution`)
- **Feeds:** M5-01 — ADR: Select durable background execution strategy

## Research question

What mechanism should Grail use for durable, scheduled, recoverable background
execution — starting from the minimal single-operator v1 described in
[ROADMAP §33](../ROADMAP.md) and growing toward the full M5 machinery — and does
that choice require revisiting the Postgres-only persistence decision in
[ADR-0003](../adr/0003-primary-persistence.md)?

## Context

[ROADMAP §33](../ROADMAP.md) sets the first release as a deterministic monitor that
runs persistent searches on a schedule, deduplicates against history, and pushes new
or meaningfully changed listings to Telegram. Its execution is deliberately minimal:
**one background process (scheduler + worker combined), a durable jobs table, and
simple retry** — no lease-based concurrent claiming, no `FOR UPDATE SKIP LOCKED`, and
no second worker until one is actually justified. The full M5 capability set
(leases, recovery, concurrency, coalescing, suppression) is deferred.

[ADR-0003](../adr/0003-primary-persistence.md) chose PostgreSQL as the single primary
store precisely so that the execution layer can grow from a single loop to
lease-based concurrent claiming (`SKIP LOCKED`) **without a database migration**.
[ARCHITECTURE §12](../ARCHITECTURE.md) already specifies the execution concepts this
research must respect: a durable jobs table with the listed attributes, short-transaction
claiming, long-running work outside the claim transaction, time-limited worker leases,
at-least-once delivery with idempotent application operations, coalesced missed runs,
failure-classified retries with bounded backoff, and cooperative cancellation. The
constraint is a single self-hosting operator on limited hardware: new infrastructure
must solve a demonstrated problem ([ROADMAP §2.6, §31](../ROADMAP.md)).

This note surveys the realistic options against that reality so the eventual M5-01 ADR
has an evidence base, and records the trigger conditions for moving up the ladder.

## Evaluation criteria

Options are compared on the properties M5 and ARCHITECTURE §12 require:

- **Durability** — do queued jobs survive process and machine restarts?
- **Retries** — built-in failure handling with backoff and attempt limits.
- **Scheduling** — periodic execution, missed-run handling, time-zone awareness.
- **Recovery** — reclaiming work abandoned by a crashed worker (leases/visibility timeout).
- **Postgres fit** — can it run on the existing Postgres with no new broker/daemon?
- **Operational complexity** — moving parts a single operator must run and monitor.
- **Maturity / licensing** — production track record and a permissive licence.
- **Transactional enqueue** — can a job be enqueued in the same transaction as the
  domain write that causes it? (The key correctness property for at-least-once —
  see [ARCHITECTURE §12.4, §19](../ARCHITECTURE.md).)

## Alternatives surveyed

Grouped by category, since the categories decide most of the outcome.

### A. Postgres-native job queues (no extra infrastructure)

- **Hand-rolled durable jobs table on Postgres.** A `jobs` table claimed with
  `FOR UPDATE SKIP LOCKED` inside a short transaction, with `attempts` + `run_at` for
  retry and a lease column for recovery. This is exactly the mechanism ADR-0003 and
  ARCHITECTURE §12 are written around. Zero new dependencies; full control; scheduling
  and retry are code we write. `SKIP LOCKED` is stable and well understood (PostgreSQL
  9.5+). The cost is that leases, reaping, coalescing, and backoff are our code to get
  right and test.
- **[Procrastinate](https://procrastinate.readthedocs.io/).** A Postgres-only task
  queue (MIT) built on exactly this pattern: `SKIP LOCKED` claiming plus `LISTEN/NOTIFY`
  for low-latency wakeups, with built-in retries, periodic (cron-style) tasks, and an
  async worker. No broker. It is the natural "don't hand-roll it" fallback and shares
  Grail's Postgres assumptions.
- **[pgqueuer](https://github.com/janbjorge/pgqueuer) / [PGMQ](https://github.com/tembo-io/pgmq).**
  Also Postgres-native (`SKIP LOCKED` / queue-as-extension). Younger and thinner on
  scheduling and retry policy than Procrastinate; noted for completeness, not recommended.

### B. Broker-backed task queues

- **Celery, Dramatiq, RQ, arq.** Mature, feature-rich distributed task queues — but all
  require **Redis or RabbitMQ** as a broker (arq and RQ are Redis-only; Celery/Dramatiq
  expect Redis/RabbitMQ). Adding a broker introduces a second stateful system with its
  own durability, backup, and monitoring story, and splits execution state across two
  stores — which breaks the transactional-enqueue property and directly contradicts
  ADR-0003's Postgres-only decision and the "no distributed message brokers"
  deferral ([ROADMAP §31](../ROADMAP.md)). Rejected for v1 and for M5.

### C. Schedulers (not queues)

- **APScheduler.** An in-process scheduler with cron/interval/date triggers and a
  pluggable (incl. SQLAlchemy) job store. It schedules *when* things run; it is **not a
  durable work queue with claiming, leases, retry classification, or multi-worker
  recovery**. It could supply the scheduling half later, but it does not answer the
  durable-execution question on its own, and 4.0 remains pre-release. Useful as a
  component, not as the strategy.

### D. Durable-workflow engines

- **Temporal, DBOS, Restate, and similar.** Durable-execution/workflow engines that make
  long-running, resumable workflows a first-class primitive. Temporal needs its own
  server (or cloud) — a large operational surface explicitly deferred in
  ARCHITECTURE §12.8 and ROADMAP §31. **DBOS** is lighter and notably **stores its
  state in Postgres**, which keeps it in the single-store spirit. Both are premature:
  Grail has no durable *workflows* until agent orchestration (≈ M7), and
  [ARCHITECTURE §12.8](../ARCHITECTURE.md) already frames engine adoption as a later,
  requirement-driven decision. Revisit at M7 ([ROADMAP M7-20](../ROADMAP.md)), evaluating
  DBOS before Temporal on operational-footprint grounds.

## Comparison

| Option | Durability | Retries | Scheduling | Recovery | Postgres fit | Ops complexity | Maturity / licence | Transactional enqueue |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Hand-rolled jobs table (v1)** | Yes (table) | Hand-rolled (`attempts`+`run_at`) | Hand-rolled ticker | Hand-rolled lease + reaper | Native — no new infra | Lowest infra; most of *our* code | We own it; `SKIP LOCKED` mature | Yes — insert in domain txn |
| **Procrastinate (fallback)** | Yes (Postgres) | Built-in | Built-in periodic | `SKIP LOCKED` + stalled-job handling | Native — no new infra | Low; one library | Active, MIT, Postgres-only | Yes — within a Postgres txn |
| Celery / Dramatiq / arq / RQ | Via broker | Built-in | Partial (beat/cron add-ons) | Via broker visibility | **Needs Redis/RabbitMQ** | High — second stateful system | Very mature; permissive | **No** — split store, broker ≠ domain txn |
| APScheduler | Via job store | No (scheduler only) | Yes (strength) | No claiming/lease model | Jobstore on Postgres | Low, but incomplete | Mature; 4.0 pre-release | N/A — not a queue |
| Temporal | Yes | Built-in | Built-in | Built-in (strong) | Separate server/state | **High — dedicated cluster** | Very mature; MIT | Indirect (workflow model) |
| DBOS | Yes | Built-in | Built-in | Built-in | **State in Postgres** | Medium; library + conventions | Newer; permissive | Yes — Postgres-backed |

## Recommendation

**v1 — adopt a hand-rolled durable jobs table on PostgreSQL using
`FOR UPDATE SKIP LOCKED`.** It is the exact mechanism ADR-0003 and ARCHITECTURE §12
are designed for, adds zero new infrastructure, fits the single-operator constraint,
and preserves transactional enqueue. Per ROADMAP §33 the very first cut can be even
simpler — a single scheduler+worker process with a durable table and simple retry,
*without* `SKIP LOCKED` or leases — because there is only one claimer; `SKIP LOCKED`
and leasing are the first, low-cost step up (same table, same engine) the moment a
second worker is justified.

**Documented fallback — [Procrastinate](https://procrastinate.readthedocs.io/).**
If hand-rolling the retry/lease/periodic machinery proves to be avoidable effort, adopt
Procrastinate: it is Postgres-native (MIT), implements the same `SKIP LOCKED` pattern,
and provides built-in retries and periodic tasks plus `LISTEN/NOTIFY` wakeups — all
without a broker and without disturbing ADR-0003. It is a drop-in realisation of the
same strategy, not a different one, so moving to it is cheap and reversible.

**Rejected:** Celery / Dramatiq / arq / RQ (require Redis or RabbitMQ → violate the
Postgres-only decision and the no-broker deferral); APScheduler as the strategy (a
scheduler, not a durable claiming queue; 4.0 still pre-release — usable later as the
scheduling component only); Temporal / DBOS and other durable-workflow engines
(premature — no durable workflows until ≈ M7; large or newer operational surface).

### Does this revisit ADR-0003? No — it reinforces it.

Every recommended and fallback option runs **on the existing PostgreSQL instance with
no additional infrastructure**. The only options that would force a persistence change
are the broker-backed queues, which are rejected for that exact reason. ADR-0003's
"direct path to `SKIP LOCKED` concurrent claiming with no engine change" is confirmed by
this survey, not challenged. **ADR-0003 holds and is not reopened by this spike.**

## Minimal v1 design sketch

A concrete shape for the first cut, consistent with ARCHITECTURE §12. Code and the
binding decision belong to M5-01 and M5-02; this is the sketch that gates the ADR.

- **One `jobs` table** with the ARCHITECTURE §12.2 attributes: `id`, `type`, a payload
  reference, `idempotency_key`, `status` (`ready | running | done | failed`), `run_at`,
  `attempts`, `max_attempts`, `lease_owner`, `lease_expires_at`, timestamps, and failure
  metadata.
- **A partial index on `run_at WHERE status = 'ready'`** so the claim query stays cheap
  as completed rows accumulate.
- **Claim-and-flip in a short transaction:** `SELECT ... WHERE status='ready' AND
  run_at <= now() ORDER BY run_at FOR UPDATE SKIP LOCKED LIMIT 1`, then flip to
  `running` and set the lease. The single-process first cut can start without `SKIP
  LOCKED` (one claimer), adding it as the first upgrade step.
- **Process the job OUTSIDE the claim transaction** (ARCHITECTURE §12.2) — long-running
  marketplace work must not hold row locks.
- **Retry via `attempts` + `run_at`:** on retryable failure, increment `attempts` and
  push `run_at` out with bounded exponential backoff + jitter; on `attempts >=
  max_attempts` or a non-retryable class, mark `failed` (classification per
  ARCHITECTURE §12.6).
- **Lease + reaper sweep:** a periodic sweep returns `running` jobs whose
  `lease_expires_at` has passed to `ready`, giving crash recovery (ARCHITECTURE §12.3).
- **Idempotent handlers (at-least-once):** correctness rests on idempotent application
  operations, stable logical identifiers, and DB uniqueness constraints — never on
  exactly-once delivery (ARCHITECTURE §12.4).
- **One in-process scheduler ticker:** periodically enqueues due searches, coalescing
  missed runs rather than replaying every interval, and preventing overlapping runs of
  the same intention (ARCHITECTURE §12.5).
- **Transactional enqueue is the key correctness property:** insert the job row in the
  **same transaction** as the domain write that causes it, so a committed business
  change always has its follow-up job and a rollback leaves neither (ARCHITECTURE
  §12.4, §19). This is why a broker-backed queue is the wrong shape — it splits the two
  writes across two stores.

## Upgrade triggers

Move up the ladder only on demonstrated need ([ROADMAP §2.6, §31](../ROADMAP.md)):

- **A second worker is justified** → add lease-based `FOR UPDATE SKIP LOCKED` claiming
  and the reaper sweep (same table, same engine — no migration).
- **Scheduling grows beyond a simple ticker** (overlap control, time-zone/cron rules,
  robust coalescing) → adopt Procrastinate periodic tasks, or add APScheduler as the
  scheduling component.
- **Measured DB contention from the queue** → move the queue to a dedicated PostgreSQL
  instance before considering any non-Postgres option.
- **Durable, resumable workflows appear** (≈ M7 agent orchestration) → evaluate a
  durable-workflow engine, DBOS (Postgres-backed) before Temporal — per
  ARCHITECTURE §12.8 and [ROADMAP M7-20](../ROADMAP.md).
- **A measured throughput ceiling** that Postgres provably cannot meet → only then
  reconsider a Redis/broker-backed queue, with a superseding ADR and the
  deferred-capability review in [ROADMAP §31](../ROADMAP.md).

## Remaining risks

- Hand-rolled lease/reaper and backoff logic is correctness-sensitive; it must land with
  the worker-recovery and concurrency tests called for in M5-17.
- "Meaningful change" / notification de-duplication rules (ROADMAP §33, M5-14/M5-15) are
  resolved during the build with code in hand, not here.
- The Procrastinate-vs-hand-rolled line is an implementation call deferred to M5-01/M5-02
  once the retry/lease surface is concretely in front of us; both sit on the same engine,
  so the decision is cheap to defer and cheap to reverse.

## Completion criteria

- [x] Research question addressed.
- [x] Options surveyed with trade-offs recorded (comparison table).
- [x] Recommended minimal approach and upgrade triggers documented.
- [x] ADR-0003 impact assessed (confirmed, not revisited).
- [x] Remaining uncertainty explicitly identified.

## References

- [docs/ROADMAP.md](../ROADMAP.md) — §6 (M1-10), §33 (initial execution plan), §10 (M5),
  §31 (deferred capabilities)
- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §12 Execution Architecture, §19 reliable
  post-transaction effects
- [ADR-0003](../adr/0003-primary-persistence.md) — Primary persistence (Postgres-only)
- Issues: [#31](https://github.com/mishaivchenko/grail/issues/31) (this spike, M1-10),
  [#32](https://github.com/mishaivchenko/grail/issues/32) (M1-11, persistence ADR); informs M5-01
- [Procrastinate](https://procrastinate.readthedocs.io/) · [APScheduler](https://apscheduler.readthedocs.io/)
  · [Temporal](https://temporal.io/) · [DBOS](https://www.dbos.dev/) ·
  [PostgreSQL `SKIP LOCKED`](https://www.postgresql.org/docs/current/sql-select.html#SQL-FOR-UPDATE-SHARE)
