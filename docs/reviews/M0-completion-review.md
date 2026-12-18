# M0 — Engineering Foundation: Completion Review

| Metadata | Value |
| --- | --- |
| Milestone | M0 — Engineering Foundation |
| Reviewed against | docs/ROADMAP.md §5 (M0 Acceptance Criteria) |
| Date | 2026-12-17 |
| Outcome | **Complete — all 9 acceptance criteria verified with evidence** |
| Method | Clean clone into `/tmp/grail-m0-verify` at `main` HEAD `ca2fbc7`, plus repository inspection |

This review closes #10. It verifies the Engineering Foundation milestone against each
acceptance criterion in ROADMAP §5 with concrete evidence (command output or `file:line`),
and prepares the next milestone (M1) as a GitHub backlog.

## 1. Scope

M0 was delivered as a consolidated set of nine issues (#1–#9), all merged into `main`.
Per ROADMAP §20.6, roadmap planning identifiers (`M0-01…M0-15`) do not map one-to-one onto
GitHub issue numbers; the delivered set covers the M0 scope in §5 while following the
"thin M0" sequencing in ROADMAP §33.

## 2. Verification of acceptance criteria

Verification was performed in a **fresh clone** to prove reproducibility, not against the
working tree:

```
$ git clone https://github.com/mishaivchenko/grail.git /tmp/grail-m0-verify
$ cd /tmp/grail-m0-verify && git log --oneline -1
ca2fbc7 Merge pull request #21 from mishaivchenko/docs/issue-9-dev-workflow
```

| # | Criterion (ROADMAP §5) | Status | Evidence |
| --- | --- | --- | --- |
| 1 | A developer can clone the repository and reproduce the development environment | ✅ | `uv sync` (uv 0.11.5) in the clean clone installed the full environment — runtime (fastapi, pydantic-settings, uvicorn) and dev (pytest 9.2.0, pyright 1.1.414, ruff 0.17.8, httpx) |
| 2 | Dependencies are declared and locked | ✅ | `pyproject.toml:6-10` (runtime deps) and `:16-22` (dev group); `uv.lock` committed (143 KB); CI installs with `uv sync --frozen` (`.github/workflows/ci.yml:22`) |
| 3 | The application starts successfully | ✅ | `uv run uvicorn grail.interfaces.http.app:create_app --factory` started cleanly; `create_app()` also constructs under `TestClient` |
| 4 | A health endpoint returns a valid response | ✅ | `GET /health` → `200 {"status":"ok"}` via both `TestClient` and a live `curl` against the running server |
| 5 | Formatting, linting, type checking, and tests can be executed locally | ✅ | `scripts/agent-verify.sh` in the clean clone: ruff format (`23 files already formatted`), ruff lint (`All checks passed!`), pyright strict (`0 errors, 0 warnings`), pytest (`2 passed`), doc checks (`[check-docs] OK`) |
| 6 | CI executes the same quality checks | ✅ | `.github/workflows/ci.yml:28` runs the same aggregate `scripts/agent-verify.sh`; latest `main` run (`ca2fbc7`, push) concluded **success** |
| 7 | Core documentation is available in the repository | ✅ | `docs/`: ARCHITECTURE, DEVELOPMENT, DOMAIN_MODEL, PRODUCT_VISION, ROADMAP, plus `adr/`; root: README, CONTRIBUTING, AGENTS |
| 8 | Architectural decisions have explicit statuses | ✅ | ADR-0001/0002/0003/0005 each declare `**Status:** Accepted` (line 3) and are tabulated in `docs/adr/README.md` |
| 9 | No unnecessary application modules or infrastructure are introduced | ✅ | `src/grail` is minimal: `config/settings` + `interfaces/http/{app,health}`. No marketplace, agents, persistence, or workers introduced prematurely (consistent with §5 "Out of Scope" and §33) |

### Single-command reproduction

```
$ git clone https://github.com/mishaivchenko/grail.git /tmp/grail-m0-verify
$ cd /tmp/grail-m0-verify
$ uv sync
$ uv run bash scripts/agent-verify.sh
[agent-verify] documentation consistency
[check-docs] OK
[agent-verify] ruff format + lint
23 files already formatted
All checks passed!
[agent-verify] pyright
0 errors, 0 warnings, 0 informations
[agent-verify] pytest
..                                                                       [100%]
[agent-verify] OK
```

## 3. Observations (not defects)

- **Issue vs roadmap IDs.** M0 shipped as #1–#9, not the 15 candidate `M0-*` identifiers;
  expected per ROADMAP §20.6 and the "thin M0" sequencing in §33.
- **ADR-0004 numbering gap.** `0004` is intentionally reserved, not missing — recorded as
  `Reserved — not yet written` in `docs/adr/README.md` and `docs/ARCHITECTURE.md`.
- **Early M1 work.** #11 ("Spike: OLX retrieval feasibility") is already closed — this is
  M1 territory delivered early (ROADMAP §33, step 2). It is referenced from the M1 backlog
  (M1-01, M1-05) to avoid duplication.
- **Benign test warning.** The Starlette `TestClient` deprecation warning is already
  suppressed via `filterwarnings` in `pyproject.toml:46`.

## 4. Milestone review (ROADMAP §32)

- **Product outcome.** A reproducible development environment and a minimal running
  application with a health endpoint — a working foundation, useful independently of later
  milestones.
- **Engineering outcome.** The modular-monolith structure (ADR-0002) is seeded but not
  over-built; module boundaries remain appropriate. No notable technical debt introduced.
- **Operational outcome.** CI runs the exact local verification aggregate, so local and CI
  results cannot diverge.
- **Planning outcome.** M1 remains the appropriate next milestone; its backlog is now
  created (below). Two M1 decisions were partly pre-empted during M0 (persistence — ADR-0003;
  marketplace acquisition — ADR-0005) and are reflected as overlap notes in the M1 issues.

## 5. M1 preparation

The next milestone was prepared as a GitHub backlog (no M1 research performed):

- **Milestone:** "M1 — Feasibility and Technical Research" (goal, scope, acceptance
  criteria from ROADMAP §6).
- **Labels added** (ROADMAP §20.3): `area:marketplace`, `area:models`, `area:agents`,
  `area:persistence`, `area:execution`.
- **14 candidate issues (M1-01…M1-14)** created from ROADMAP §6, in the repository issue
  format, with `type` / `area` / `priority` labels and dependency references. Issues that
  overlap decisions already made (M1-01 vs #11; M1-11 vs ADR-0003; M1-12 vs ADR-0005/§33)
  carry explicit overlap notes.

| Roadmap ID | Issue | Labels |
| --- | --- | --- |
| M1-01 | #22 Research permitted OLX data access methods | spike / marketplace / p1 |
| M1-02 | #23 Research permitted Shafa data access methods | spike / marketplace / p2 |
| M1-03 | #24 Research alternative marketplace and retailer sources | spike / marketplace / p2 |
| M1-04 | #25 Define marketplace source capability matrix | documentation / marketplace / p2 |
| M1-05 | #26 Investigate listing identity and availability signals | spike / marketplace / p1 |
| M1-06 | #27 Validate local Kimi inference endpoint | spike / models / p2 |
| M1-07 | #28 Evaluate local model structured output capabilities | spike / models / p2 |
| M1-08 | #29 Evaluate local model tool-calling capabilities | spike / models / p2 |
| M1-09 | #30 Compare PydanticAI with alternative agent approaches | spike / agents / p2 |
| M1-10 | #31 Research durable background execution options | spike / execution / p2 |
| M1-11 | #32 ADR: Select primary persistence strategy | adr / persistence / p2 |
| M1-12 | #33 ADR: Select initial marketplace integration | adr / marketplace / p1 |
| M1-13 | #34 ADR: Define model integration boundary | adr / models / p2 |
| M1-14 | #35 Document technical risks and mitigation strategies | documentation / architecture / p2 |

## 6. Conclusion

M0 — Engineering Foundation is **complete**: all nine acceptance criteria are verified with
evidence from a clean clone, and the Foundation Gate (ROADMAP §28) is satisfied —
reproducible environment, passing CI, basic test infrastructure, core documentation, and
development conventions are all in place. M1 is drafted and ready. Closes #10.
