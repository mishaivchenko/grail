# ADR-0006: Autonomous development factory — authority boundaries and merge governance

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

Grail is developed in parallel with an autonomous **development factory**: a set of coding
agents that consume GitHub issues and produce reviewed, merged pull requests with minimal
human involvement. The intent is to keep otherwise idle model subscriptions working daily —
including while the developer is away — rather than through interactive, one-shot generation
(which [CONTRIBUTING.md](../../CONTRIBUTING.md) already forbids). The factory must be able to
change Grail's sources and, over time, **itself**, so that product and tooling evolve together.

This forces an architectural decision because the factory touches the same levers as the
product: it opens branches, merges to `main`, and — if unconstrained — could weaken the very
checks that are supposed to guarantee quality. Three facts shape the decision:

1. **Compute and models.** Agent steps run on the developer's Mac (subscription/API now; local
   models on a Mac Mini later for the cheaper roles). This is deliberate: it burns idle
   subscription capacity instead of per-token API billing for the expensive role.
2. **The human is the scarce resource.** The developer's only intended responsibilities are
   confirming that the *product* meets expectations and that the *factory* produces work that
   meets expectations — not reviewing every diff.
3. **A self-modifying, auto-merging agent loop is a safety surface.** Left ungoverned it can
   reward-hack its own gates (delete tests, loosen lint, edit the verification script) to turn
   a check green, or disable the very review that would catch a bad change to itself.

A deliberate distinction underlies this ADR: these are **development-time coding agents** that
build Grail and legitimately need shell, filesystem, and git access. They are **not** Grail's
**product-runtime** agents, which [AGENTS.md](../../AGENTS.md) ("Agent and model development",
line 109) requires never receive unrestricted shell, filesystem, database, credential, or
network access. That restriction governs the product; this ADR governs the tooling. Keeping the
two authority models explicitly separate avoids a false contradiction.

## Decision drivers

- **Human-controlled autonomy** — agents never expand their own permissions, budgets, or reach
  ([AGENTS.md](../../AGENTS.md), line 46); architecturally significant changes require explicit
  approval (lines 66–69).
- **Minimal, meaningful human attention** — control concentrated at a few high-leverage points,
  not spread across every PR.
- **No reward hacking** — the factory must be structurally unable to weaken its own quality bar.
- **The "is a human required?" decision must stay deterministic** — it governs oversight and must
  not itself be delegated to a model that could be wrong or persuaded.
- **GitHub as the source of truth** — issues, PRs, checks, and labels are the state and the
  dashboard; everything is traceable and reviewable.
- **Provider independence** — roles bind to models behind an adapter (AGENTS.md, line 47).
- **Deterministic first** — deterministic software owns orchestration, scheduling, risk
  classification, and merge decisions; models are used only for interpretation and judgment.

## Considered alternatives

### A. Separate-repo factory with authority classes and human-gated governance (chosen)

The factory lives in its own repository (`grail-factory`) and operates on Grail from the
outside via git and the GitHub API. Changes are partitioned into authority classes with
different gates, and the deterministic orchestrator — not a model — owns the merge decision and
the classification of what requires a human.

### B. Single-repo factory with path-protected gates

The factory lives inside `grail` under a directory, with path rules protecting the gate files.
Simpler operationally, but the boundary rests on path rules a writer agent can see and could
bypass, and product and factory CI entangle. Viable as a fallback, rejected as the primary
shape because the isolation is weaker than a repository boundary.

### C. Fully autonomous, including self-modification auto-merge

The factory changes itself through the same auto-merge path as product code. Maximum autonomy,
but it can disable its own brakes and review its own changes with the modified version — a
direct violation of human-controlled autonomy. Rejected.

### D. Assistant-only: a human merges every PR

The factory proposes; the human reviews and merges everything. Safest, but makes the human the
bottleneck and defeats the goal of daily operation without the developer present. Rejected.

## Decision

Grail's development is driven by an autonomous factory under the following boundaries:

1. **Topology.** The factory is a **separate repository** (`grail-factory`) that operates on
   `grail` externally via git and the GitHub API. Its code is physically unreachable by the
   agents working inside `grail`.
2. **Roles.** A pipeline of bounded, separately-invoked roles — `groomer → writer → reviewer →
   CI-gate` — each with fresh context, handing off only through GitHub artifacts (issues, diffs,
   reviews, checks). The groomer brings an issue to the Definition of Ready or marks it blocked
   before any code is written.
3. **Change authority classes.**
   - **Class P — product code:** flows through the pipeline; eligible for governed auto-merge.
   - **Class G — the gates themselves** (the verification aggregate `scripts/agent-verify.sh`,
     CI configuration, lint/type configuration, and an issue's acceptance criteria): a writer
     working a product issue may **not** modify them; any such need is an escalation to the
     human. This removes reward-hacking as a path to a green check.
   - **Class F — the factory itself:** the factory may propose changes to itself as pull
     requests, reviewed by the **current pinned** version (never the modified one), and
     **merged only by the human**; the factory version is pinned and revertible.
4. **Risk classification.** Whether a change is **high-risk** is decided **deterministically**
   by the orchestrator from the diff, using the architecturally-significant list in
   [AGENTS.md](../../AGENTS.md) lines 66–69 (domain invariants, money, persistence/schema,
   cross-module contracts, security, new dependencies). The floor is default-high; a model may
   only **escalate** risk, never lower it.
5. **Merge governance.** Branch protection on `main` enforces only the deterministic and
   unarguable (CI green, no force-push, linear history). The orchestrator holds the merge
   decision: on a passing review and **low-risk** classification it squash-merges via the API;
   **high-risk** changes are labeled and left for the human even when green.
6. **Rework and escalation.** The rework loop terminates asymmetrically — a mechanical CI
   failure is retried by the writer up to twice; a substantive reviewer rejection allows one
   rework, then escalates — bounded by a per-issue budget. Escalation marks the issue blocked
   and notifies the human.
7. **Human control points.** The developer's attention is concentrated at exactly three places:
   groomed specifications at intake, high-risk changes and escalations awaiting a decision, and
   a digest of what was auto-merged. Everything green and low-risk flows past without them.

## Rationale

The design keeps the one decision that controls human oversight — "does this change need a
human?" — in deterministic code and in a tamper-resistant class (G), so no model can quietly
remove the developer from the loop, and no agent can earn a green check by weakening its exam.
A separate repository makes the factory's self-governance a physical boundary rather than a
promise. Letting branch protection enforce only CI, while the orchestrator owns the nuanced
merge decision, avoids duplicating risk logic into GitHub settings and avoids a second "bot"
approver identity, while still guaranteeing nothing red can merge. The result is genuinely
minimal human involvement that nonetheless retains real control, consistent with the project's
human-controlled-autonomy and deterministic-first principles.

## Positive consequences

- Daily autonomous progress on the Ready queue without the developer present, using otherwise
  idle subscription capacity.
- Reward hacking is structurally prevented: the gates are outside the writer's authority.
- Self-modification is possible yet safe: the factory evolves alongside the product, but every
  meta-change is human-merged and reviewed by the unmodified version, with rollback.
- Human effort collapses to three small, high-leverage lists instead of per-PR review.
- GitHub remains the single source of truth; every action is traceable and reviewable.

## Negative consequences

- The developer's machine is the compute; when it is offline the factory is idle. Accepted —
  the scheduled drain simply runs in the next window.
- A separate repository adds operational moving parts (two repos, cross-repo automation) versus
  a single-repo layout. Accepted for the stronger isolation of class F.
- Deterministic path-based risk rules are coarse: a trivial change in a sensitive path still
  calls the human. Accepted — erring toward asking is the correct failure direction, and a
  model may later escalate (never lower) to refine granularity.
- Concrete model choices and the agent runtime remain open pending M1 research. Mitigated by a
  `RoleAgent` adapter so backends are swappable, not load-bearing on one framework.

## Validation

A thin end-to-end slice (`grail-factory` T1) drives a single real issue through
`groomer → writer → PR → reviewer → CI → governed auto-merge` from a manual start, serialized,
before any scheduler or self-modification is enabled. The slice is successful when a low-risk
issue merges with no human action and a high-risk or ambiguous one is correctly withheld for
the developer. Scheduling (a `launchd` drain of the Ready queue, with an injectable launch time
for tests) and class-F self-modification are enabled only after the governed loop is proven.

## Reconsideration criteria

Revisit if: the factory produces merged changes that do not meet expectations (the risk floor
or review tiering is too weak); escalations become frequent enough that the human is again a
bottleneck (the groomer or classifier needs work); self-modification repeatedly destabilizes the
factory (class-F governance is insufficient); or a single provider-agnostic agent framework
proves able to serve all roles well, simplifying the `RoleAgent` adapter. Changes to agent
authority or budgets are themselves architecturally significant and require a superseding ADR,
not an in-place edit.

## References

- [AGENTS.md](../../AGENTS.md) — Engineering principles (human-controlled autonomy, line 46;
  provider independence, line 47); Task execution protocol (approval for significant changes,
  lines 66–69); Agent and model development (lines 97–110)
- [CONTRIBUTING.md](../../CONTRIBUTING.md) — issue lifecycle, Definition of Ready/Done, "never
  through one-shot generation"
- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §3.3 Explicit Orchestration, §3.8
  Human-Controlled Autonomy, §14 Agent Architecture
- [docs/ROADMAP.md](../ROADMAP.md) — M7 Agent Orchestration (the product-runtime analogue this
  tooling anticipates)
- [.github/workflows/ci.yml](../../.github/workflows/ci.yml) and
  [scripts/agent-verify.sh](../../scripts/agent-verify.sh) — the deterministic gate the factory
  must not weaken (class G)
- [ADR-0002](0002-modular-monolith.md) — module boundaries the risk classifier keys on
- [ADR-0005](0005-marketplace-data-acquisition.md) — precedent for a deterministic/model trust
  boundary
