# Contributing to Grail

Grail is a long-term, personal engineering project. It evolves incrementally through
well-scoped GitHub issues, architectural decisions, tests, and reviewed pull requests —
never through one-shot generation. This guide is deliberately lightweight; it complements
[AGENTS.md](AGENTS.md), which is the detailed engineering contract (coding agents must follow
both). Where this guide and AGENTS.md overlap, AGENTS.md holds the detail.

## Development workflow

For setting up a local environment and running the application, tests, and quality
checks from a clean clone, see [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md). The
contribution process itself is:

1. Pick or create a GitHub issue; confirm it meets the Definition of Ready (below).
2. Create a branch from the default branch.
3. Make focused, issue-scoped changes with meaningful commits.
4. Add or update tests and run the applicable validation.
5. Open a pull request using the template; link the issue.
6. Address review feedback; merge only after approval.

## Issue lifecycle

Issues move through: **Backlog → Ready → In Progress → Review → Done.** Blocked work keeps its
current state and is marked with the `status:blocked` label plus a note on the blocker. Issues
are typed with a `type:*` label, scoped with `area:*`, and may carry `priority:*`. Issues are
not closed until their completion has been reviewed.

GitHub is the source of truth: issues are actionable work, milestones are capability delivery,
ADRs are architectural decisions, and documentation describes current intended behavior.

## Branch conventions

Branch names are `type/issue-<number>-short-slug`, where `type` matches the issue type — for
example `feat/issue-42-search-intent-api`, `fix/issue-57-stale-availability`,
`docs/issue-12-adr-process`, `infra/issue-30-ci-pipeline`. Keep one logical change per branch.

## Commit conventions

Use short, imperative commit subjects with a type prefix:
`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`, `ci:`. Reference the issue in the body
(for example `Refs #42`). Keep commits coherent and reviewable; avoid mixing unrelated changes.

## Pull request expectations

- One focused change, traceable to an issue, with a reviewable diff.
- Fill in the [pull request template](.github/pull_request_template.md).
- No unrelated refactoring; no force-push to shared branches; no auto-merge.
- Documentation-only changes need only the relevant checklist items.

## Code quality

The project uses [Ruff](https://docs.astral.sh/ruff/) for formatting and linting, and
[Pyright](https://github.com/microsoft/pyright) for static type checking with strict mode
applied to first-party code under `src/grail`.

Run these before every commit:

```
uv run ruff format .          # auto-format
uv run ruff format --check .  # verify formatting (CI mode)
uv run ruff check .           # lint
uv run pyright                # strict type checking
```

All three commands must exit cleanly (zero errors) before a pull request is opened. See
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) §25.2 for the rationale.

Alternatively, run the single aggregate check that CI runs — it wraps formatting,
linting, typing, tests, and documentation consistency:

```
uv run bash scripts/agent-verify.sh
```

## Testing

Run the full test suite with:

```
uv run pytest
```

Tests live under `tests/`. The current layout is flat because only one layer of tests exists:

```
tests/
├── conftest.py          # shared fixtures (e.g. TestClient)
└── test_health.py       # health endpoint smoke tests
```

As the project grows, subdirectories will be introduced when they acquire real responsibility
(see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) §24). The intended future layout is:

- `tests/unit/` — domain invariants, value objects, pure-Python logic; no external services
- `tests/integration/` — PostgreSQL persistence, migrations, application use cases (Testcontainers)
- `tests/contract/` — marketplace adapter fixtures and normalization
- `tests/workflow/` — workflow branching, retry, checkpoint, and cancellation behavior
- `tests/e2e/` — full user scenarios driven through the HTTP API

Do **not** create a subdirectory until it contains at least one test with real responsibility.
Document the intended future layout in prose; do not check in empty scaffold directories.

## Testing expectations

Add or update tests appropriate to the change — unit, integration, adapter contract, workflow,
or end-to-end — and keep deterministic tests separate from probabilistic model evaluations.
Run the quality checks that exist in the repository at the time; the toolchain (uv, Ruff,
Pyright, pytest) is established incrementally during M0, so do not assume a command exists before
its issue is done. See [AGENTS.md](AGENTS.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
for details.

## Architectural decision process

Significant architectural decisions are recorded as ADRs. Read
[docs/adr/README.md](docs/adr/README.md) for when an ADR is required, the lifecycle, and the
template. Propose a decision as an ADR with status `Proposed`; it becomes `Accepted` only after
explicit review. Do not open an ADR for routine implementation details.

## Documentation requirements

Update the relevant documentation in the same change when behavior or accepted architecture
changes. Keep README, AGENTS.md, and the `docs/` set consistent with the code.

## AI-assisted development

Coding agents and AI assistance are expected and welcome, under [AGENTS.md](AGENTS.md).
AI output is reviewed like any other contribution: it must be understood by the author, meet the
Definition of Done, respect architectural boundaries, and introduce no unverified claims. The
contributor who opens the PR is responsible for the change regardless of how it was produced.

## Definition of Ready

An issue is ready to start when it has:

- Clear context and a bounded objective.
- Explicit scope (and exclusions where useful).
- Verifiable acceptance criteria.
- Known dependencies identified (and not blocking).
- Appropriate labels and a milestone.

## Definition of Done

- Acceptance criteria met; scope not exceeded.
- Relevant tests added/updated and passing.
- Applicable quality checks pass where available.
- Architectural boundaries and dependency rules respected.
- Security considerations addressed; no secrets committed.
- Relevant documentation and ADRs updated.
- Change is traceable to its issue and reviewed before merge.
