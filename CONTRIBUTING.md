# Contributing to Grail

Grail evolves through bounded issues, tests, architectural decisions, and reviewed changes.
Coding agents follow [AGENTS.md](AGENTS.md). Setup, configuration, and validation commands
live in [DEVELOPMENT.md](docs/DEVELOPMENT.md).

## Development workflow

1. Pick or create a GitHub issue and check the Definition of Ready below.
2. Create a branch from the default branch.
3. Make focused changes, add relevant tests, and update documentation.
4. Run the [quality checks](docs/DEVELOPMENT.md#quality-checks).
5. Open a PR using the [template](.github/pull_request_template.md) and link the issue.
6. Address review feedback. Merge and close the issue after review and approval.

Issues progress through **Backlog → Ready → In Progress → Review → Done**. Blocked work
retains its state and gets `status:blocked` plus a blocker note. Use `type:*`, `area:*`, and
applicable `priority:*` labels. GitHub issues own actionable work, milestones own delivery,
ADRs own decisions, and documentation describes intended behavior.

## Branch conventions

Use `type/issue-<number>-short-slug`, for example `feat/issue-42-search-intent-api`,
`fix/issue-57-stale-availability`, `docs/issue-12-adr-process`, or `infra/issue-30-ci-pipeline`.
Keep one logical change per branch.

## Commit conventions

Use imperative subjects prefixed with `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`,
or `ci:`. Reference the issue in the body, such as `Refs #42`.

## Pull request expectations

- Keep the diff focused, reviewable, and traceable to an issue.
- Explain changes, reasons, validation, limitations, and follow-up work.
- Exclude unrelated refactoring and user changes. No force-push. No auto-merge, except the
  governed development factory orchestrator auto-merging low-risk product PRs per
  [ADR-0006](docs/adr/0006-autonomous-development-factory.md); high-risk and all factory
  self-changes require human merge ([ADR-0010](docs/adr/0010-factory-self-improvement-meta-loop.md)).
- Documentation-only changes need only the applicable checklist items.

## Code quality

Run `uv run bash scripts/agent-verify.sh` before committing. It aggregates documentation,
Ruff format/lint, strict Pyright checks on `src/`, and pytest when available. All applicable
checks must pass before opening a PR. See [DEVELOPMENT.md](docs/DEVELOPMENT.md#quality-checks).

## Testing

The current `tests/` directory contains the shared fixture and health smoke tests. Add test
subdirectories only when they have real responsibilities. Future categories include unit,
integration, adapter contract, workflow, and end-to-end tests. See
[architecture §23](docs/ARCHITECTURE.md#23-testing-strategy) and
[§24](docs/ARCHITECTURE.md#24-repository-structure). Keep deterministic software tests
separate from probabilistic model evaluations. Run checks relevant to the change.

## Architectural decision process

Use the [ADR lifecycle and template](docs/adr/README.md). Significant decisions start as
`Proposed` and become `Accepted` after explicit review. Routine implementation details do
not require ADRs. The approval boundary is defined in [AGENTS.md](AGENTS.md).

## Documentation requirements

Update the canonical source when behavior or accepted architecture changes. Distinguish
implemented capabilities from intended design. Use the [documentation map](docs/README.md)
and [maintenance workflow](docs/DOCUMENTATION.md), including derived visuals when relevant.

## AI-assisted development

AI output receives normal contribution review. The PR author is responsible for understanding
and validating it, meeting architectural boundaries, and removing unsupported claims.

## Definition of Ready

An implementation issue needs clear context and objective, bounded scope, verifiable acceptance
criteria, identified non-blocking dependencies, relevant labels and milestone, and planned
validation. Resolve blocking design questions. Research issues retain the uncertainty they aim
to investigate. See [roadmap §24](docs/ROADMAP.md#24-definition-of-ready).

## Definition of Done

Meet [the engineering checklist](AGENTS.md#definition-of-done), including scope and acceptance,
relevant tests/checks, boundaries, security, documentation, and traceability. Review is required
before merge. Agent-related work additionally follows [roadmap §25](docs/ROADMAP.md#25-definition-of-done)
for typed contracts, budgets, validation, test doubles, evaluations where relevant, provenance,
and uncertainty handling.
