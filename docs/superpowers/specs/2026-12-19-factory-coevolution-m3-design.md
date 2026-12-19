# Factory Co-Evolution & M3-by-Agents — Design (Variant B)

| Metadata | Value |
| --- | --- |
| Date | 2026-12-19 |
| Status | Draft — awaiting review |
| Repos | `mishaivchenko/grail` (target), `mishaivchenko/grail-factory` (tool) |
| Related | ADR-0006 (governed loop), ROADMAP.md §7–8 (M2/M3), DOCUMENTATION_AUDIT.md §DOC-003 |

## 1. Goal

Deliver the **M3 — Deterministic Search Pipeline** scope primarily through the
autonomous factory, while the factory itself **learns and improves in parallel**.
Every improvement to the factory passes **human review** before merge. The factory
must stay simple (not overloaded) yet capable enough to carry feature work.

## 2. Decisions (agreed)

1. **Variant B — governed meta-loop.** `grail-factory` becomes a target repo of its
   own issues; the factory can propose changes to itself, but **all factory
   self-changes are human-merged** (consistent with ADR-0006's existing rule).
2. **Retro step ends every issue cycle.** A 4th role, after merge/withhold, answers:
   *"In the area of this issue, can/should we update the factory, and would it fix
   problems or add new ones?"*
3. **Retro proposals land as draft issues in `grail-factory`** labelled
   `factory-proposal` + `needs-triage`, deduped against open proposals. Human triages;
   accepted proposals flow through the normal governed pipeline.
4. **Order of work: factory prerequisites first**, then run M3 on the improved factory.

## 3. Current factory baseline (evidence)

Confirmed by reading `grail-factory` source:

- Manual one-shot CLI `grail-factory run --issue N`; no queue/scheduler/daemon.
- Three serial, isolated roles: Groomer → Writer → Reviewer. No shared memory.
- Quality gate = `scripts/agent-verify.sh` (ruff + pytest); controller owns commit/push/PR.
- **Auto-merge only for additive edits to 4 allowlisted test files** (`policy.LOW_RISK_TESTS`);
  everything else → `status:blocked`, merge withheld, exit `2`.
- **No self-modification** (`PROTECTED_TREES` forbid it; deferred by ADR-0006).
- **No cross-cycle learning**; only persisted state is `model-health.json` (cooldowns).
- Only 2 real runs to date: #50→#51 (not merged) and #52→#54 (merged after a manual
  ruff-format fix — a real verification-gap signal).

## 4. The governed meta-loop

```
grail issues  ──▶ [Groomer ▶ Writer ▶ Reviewer ▶ PR/merge] ──▶ [Retro] ──┐
                                                                          │ proposes
grail-factory issues ◀── human triage ◀── draft factory-proposal ◀───────┘
        │
        └─▶ [same governed pipeline] ─▶ factory self-PR ─▶ HUMAN MERGE ONLY
```

- **Two separate queues.** Target-repo work (grail) and factory self-improvement
  (grail-factory) are distinct. Factory self-PRs are **never** auto-merged.
- **Version pinning per batch.** An M3 batch runs on a pinned factory version. Factory
  self-changes are applied **between batches**, never mid-batch, to avoid degrading the
  tool executing the remaining M3 work.

## 5. The Retro step (specification)

One **cheap, read-only** agent call at the end of each cycle. Not a panel.

**Inputs:** the issue text, the final merged/withheld diff, and the run-journal
(retry count, review rework count, local-gate + CI results, merge outcome & reason,
model fallbacks).

**Output (structured):**

| Field | Values | Notes |
| --- | --- | --- |
| `change_warranted` | `yes` \| `no` | **Defaults to `no`**; `yes` requires ≥1 concrete telemetry signal |
| `root_cause` | `issue` \| `factory` \| `task-difficulty` | Only `factory` produces a proposal |
| `area` | `groomer` \| `writer-policy` \| `low_risk-scope` \| `verify-gate` \| `routing` | Which component |
| `evidence` | list | Concrete signals from **this** run only |
| `proposed_change` | one line | — |
| `risk` | text | What it would fix / what it might break |
| `confidence` | `low` \| `med` \| `high` | — |

**Routing:** if `change_warranted = yes` and `root_cause = factory`, file a draft issue
in `grail-factory` (`factory-proposal`, `needs-triage`), after dedup against open
proposals. Otherwise emit a one-line "no change" verdict in the run output.

## 6. Prerequisites (critical path, in `grail-factory`)

Executed first, in order:

- **F1 — Fix the verification gap (in `grail`).** Root cause confirmed:
  `grail/scripts/agent-verify.sh` guards ruff/pyright/pytest behind `command -v`, so any
  invocation without the venv on `PATH` **silently skips** them and still prints
  `[agent-verify] OK` — a false pass (the #52 symptom class). Fix: these tools are already
  adopted (`pyproject.toml`), so the gate must **require** them and fail loudly when absent,
  not skip. (import-linter stays conditional until `.importlinter` lands.) First live Retro
  test case.
- **F2 — Run-journal + per-cycle metrics.** A consumable per-run record (retries,
  rework, gate/CI outcomes, merge result, fallbacks). Fuel for Retro and for trend data.
- **F3 — ADR-0010 (meta-loop authority).** Authorize the human-gated meta-loop. Define
  what Retro **may** propose (prompts, policy constants, routing, verify-gate) and what
  it **may not** — e.g. it may not propose auto-widening the factory's own merge authority
  without an explicit human ADR amendment. (ADRs 0006–0009 already exist on `origin/main`;
  the next free number is 0010. ADR-0006 already governs auto-merge; this new ADR extends
  it to factory self-improvement.)
- **F4 — Retro step.** Implement the read-only 4th role, draft-issue filing, and dedup.

## 7. M3 execution model (after prerequisites)

- Factory runs M3 issues through Groom→Write→Review→PR.
- **M3 is feature code** (adapters, domain, persistence, endpoints) — far outside the
  current `LOW_RISK_TESTS` auto-merge scope. For now: factory opens PRs, **human merges
  feature PRs**. Widening auto-merge scope is itself a future `factory-proposal`,
  accepted only once trend data justifies it.
- Each M3 cycle ends with the Retro step.

## 8. Guardrails / anti-overload

- Retro is **one cheap call**, strongly biased to `no-change`; "nothing to change" is
  the normal, frequent outcome.
- Factory self-changes: separate queue, human-merge, between batches, version pinned.
- Accumulated "learnings" are **activated into Groomer context only after the
  corresponding change is accepted**, and the store is size-capped to avoid context bloat.
- Retro must attribute root cause (`issue` vs `factory` vs `task-difficulty`) so we
  don't "fix the factory" when the real fault is an underspecified issue.

## 9. Pitfalls (explicit)

- **Attribution error** — blaming the factory for a bad issue, or vice versa.
- **Bootstrapping** — a bad self-change degrades the tool mid-M3 (mitigated by §4 pinning).
- **Signal/noise** — over-proposing erodes trust (mitigated by §8 bias + dedup).
- **Retro can't *prove* safety** — it hypothesizes; real safety = factory self-tests +
  human review + ADR scope.
- **Context bloat** — unbounded learnings file (mitigated by §8 activation + cap).
- **ADR-0006 conflict** — self-mod was deferred; F3/ADR-0010 legalizes it under review.
  Also reconcile the stale "no auto-merge" lines in `AGENTS.md`/`CONTRIBUTING.md` against
  the already-Accepted ADR-0006 (pre-existing finding DOC-012), as part of F3.

## 10. Parallel independent track — M2 backlog

Independent of the factory work: create the **14 M2 issues** in `grail` from ROADMAP §7,
reconciled with DOMAIN_MODEL (SearchIntent lifecycle & attributes, Money/Constraint
value objects, BuyerProfile attributes). **M2-12 extended** to include BuyerProfile
persistence (closes the roadmap gap). Full issue-body template + labels + dependencies.

## 11. Out of scope

- Autonomous self-merge of factory changes.
- Scheduler / auto issue-selection by priority+deps (Variant C).
- Parallel multi-issue execution.
- Automatic widening of merge authority.
