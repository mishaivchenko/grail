# F1 — Harden the Verification Gate Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make `scripts/agent-verify.sh` fail loudly when an adopted quality tool (ruff, pyright, pytest) is missing from `PATH`, instead of silently skipping it and reporting a false `OK`.

**Architecture:** Extract a small, independently testable preflight (`scripts/require-tools.sh`) that exits non-zero with a clear message when any named tool is absent. `agent-verify.sh` calls it for the already-adopted tools before running them, replacing today's `command -v` soft-guards. import-linter stays conditional (not yet adopted).

**Tech Stack:** Bash, pytest (for the shell-level regression test), uv.

**Repo:** `mishaivchenko/grail` (the gate the factory runs against the target lives here).

## Global Constraints

- Python 3.13; tooling via `uv` (`uv run ...`). (verbatim: `uv sync --frozen`, `uv run bash scripts/agent-verify.sh`)
- Ruff pinned `ruff>=0.17.7` (lockfile resolves 0.17.8). Do not change pins.
- No secrets; additive changes; do not weaken existing checks.
- Quality gate command: `uv run bash scripts/agent-verify.sh` must end with `[agent-verify] OK`.
- Branch naming: `type/issue-<number>-slug` (CONTRIBUTING). File a grail issue first (type:infrastructure, area:ci) and branch e.g. `ci/issue-<n>-verify-gate-require-tools`.

---

### Task 1: `require-tools.sh` preflight + its regression test

**Files:**
- Create: `scripts/require-tools.sh`
- Test: `tests/test_require_tools.py`

**Interfaces:**
- Produces: `scripts/require-tools.sh <tool> [<tool> ...]` — exits `0` if every tool resolves on `PATH`; exits `1` and prints `[require-tools] missing required tool: <name>` (one line per missing tool) otherwise.
- Consumes: nothing.

- [ ] **Step 1: Write the failing test**

```python
# tests/test_require_tools.py
"""The verification preflight must fail loudly on a missing tool."""

import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "require-tools.sh"


def _run(args: list[str], path: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env={"PATH": path},
    )


def test_passes_when_tool_present() -> None:
    # `sh` exists in the standard bin dirs; a present tool yields success.
    result = _run(["sh"], "/usr/bin:/bin")
    assert result.returncode == 0, result.stderr


def test_fails_when_tool_missing() -> None:
    # Empty-ish PATH guarantees the tool cannot resolve; the gate must fail, not skip.
    result = _run(["definitely-not-a-real-tool"], "/nonexistent")
    assert result.returncode == 1
    assert "missing required tool: definitely-not-a-real-tool" in (
        result.stdout + result.stderr
    )
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/test_require_tools.py -v`
Expected: FAIL — `require-tools.sh` does not exist (bash exits 127 / file not found), both assertions fail.

- [ ] **Step 3: Write minimal implementation**

```bash
# scripts/require-tools.sh
#!/usr/bin/env bash
# Fail loudly when an adopted quality tool is absent, so the verification gate
# never reports success after silently skipping a check.
set -uo pipefail

missing=0
for tool in "$@"; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "[require-tools] missing required tool: $tool" >&2
    missing=1
  fi
done
exit "$missing"
```

- [ ] **Step 4: Run test to verify it passes**

Run: `uv run pytest tests/test_require_tools.py -v`
Expected: PASS (both tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/require-tools.sh tests/test_require_tools.py
git commit -m "ci: add require-tools preflight that fails on missing tools"
```

---

### Task 2: Require adopted tools in `agent-verify.sh`

**Files:**
- Modify: `scripts/agent-verify.sh`
- Test: `tests/test_verify_gate.py`

**Interfaces:**
- Consumes: `scripts/require-tools.sh` from Task 1.
- Produces: an `agent-verify.sh` that calls `require-tools.sh ruff pyright pytest` and sets `fail=1` (with a clear message) if the preflight fails, before the per-tool blocks. The ruff/pyright/pytest blocks run unconditionally (no `command -v` guard); import-linter remains conditional on `.importlinter`.

- [ ] **Step 1: Write the failing test**

```python
# tests/test_verify_gate.py
"""agent-verify.sh must fail (not print OK) when an adopted tool is unavailable."""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "agent-verify.sh"


def test_gate_fails_when_ruff_missing(tmp_path: Path) -> None:
    # A shim PATH exposing bash/git but NOT ruff simulates a venv-less invocation.
    shim = tmp_path / "bin"
    shim.mkdir()
    for tool in ("bash", "git", "sh", "cat", "cd", "dirname", "pwd", "echo"):
        src = subprocess.run(["command", "-v", tool], capture_output=True, text=True)
        # Only link resolvable binaries; shell builtins are provided by bash itself.
        if src.returncode == 0 and src.stdout.strip().startswith("/"):
            os.symlink(src.stdout.strip(), shim / tool)
    result = subprocess.run(
        ["bash", str(GATE)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        env={"PATH": str(shim)},
    )
    assert result.returncode != 0
    assert "[agent-verify] OK" not in result.stdout
    assert "missing required tool: ruff" in (result.stdout + result.stderr)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/test_verify_gate.py -v`
Expected: FAIL — current gate skips ruff silently and still prints `[agent-verify] OK`, so `returncode != 0` and the "missing required tool" assertions fail.

- [ ] **Step 3: Edit `agent-verify.sh`**

Replace the three `command -v` soft-guards for the adopted tools with a hard preflight plus unconditional runs. The file becomes:

```bash
#!/usr/bin/env bash
# Aggregated verification run by the Stop harness hook and CI.
# Adopted tools (ruff, pyright, pytest) are REQUIRED: the gate fails loudly if
# they are missing rather than silently skipping and reporting a false pass.
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
fail=0

echo "[agent-verify] documentation consistency"
bash scripts/check-docs.sh || fail=1

echo "[agent-verify] required tools"
bash scripts/require-tools.sh ruff pyright pytest || fail=1

if command -v ruff >/dev/null 2>&1; then
  echo "[agent-verify] ruff format + lint"
  ruff format --check . || fail=1
  ruff check . || fail=1
fi

if command -v pyright >/dev/null 2>&1 && [ -f pyproject.toml ]; then
  echo "[agent-verify] pyright"
  pyright || fail=1
fi

# import-linter enforces the domain -> application -> infrastructure rule (ADR-0002).
# Conditional: not yet adopted (no .importlinter in the repo).
if command -v lint-imports >/dev/null 2>&1 && [ -f .importlinter ]; then
  echo "[agent-verify] import-linter (module boundaries)"
  lint-imports || fail=1
fi

if command -v pytest >/dev/null 2>&1 && [ -d tests ]; then
  echo "[agent-verify] pytest"
  pytest -q || fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "[agent-verify] FAILED"
  exit 1
fi
echo "[agent-verify] OK"
```

Rationale: the preflight sets `fail=1` when a tool is absent, so the gate reaches `[agent-verify] FAILED` even though the per-tool `command -v` blocks still guard against calling a missing binary. The adopted tools can no longer be silently skipped into a green result.

- [ ] **Step 4: Run the regression test to verify it passes**

Run: `uv run pytest tests/test_verify_gate.py -v`
Expected: PASS — gate exits non-zero and prints the missing-tool message, not `OK`.

- [ ] **Step 5: Run the full gate to confirm no regression in the normal path**

Run: `uv run bash scripts/agent-verify.sh`
Expected: ends with `[agent-verify] OK` (ruff/pyright/pytest all present under `uv run`).

- [ ] **Step 6: Commit**

```bash
git add scripts/agent-verify.sh tests/test_verify_gate.py
git commit -m "ci: require adopted tools in verify gate (fixes silent-skip false pass)"
```

---

## Self-Review

**Spec coverage (spec §6 F1):** "the gate must require [ruff/pyright/pytest] and fail loudly when absent, not skip" → Task 2 preflight + Task 1 unit. First live Retro test case → the regression test (`test_verify_gate.py`) documents the reproduced failure. Covered.

**Placeholder scan:** none — every step has complete code/commands.

**Type/name consistency:** `scripts/require-tools.sh` and its message `[require-tools] missing required tool: <name>` are used identically in Task 1 (definition + test) and Task 2 (caller + test). Consistent.

**Open note for the executor:** the exact #52 mechanism (whether the factory's local run itself hit the silent-skip, versus a ruff-version difference) is not 100% pinned. The fix removes the silent-skip failure mode regardless. If, after this fix, a format drift still passes locally but fails CI, escalate to a ruff-version-parity investigation (compare `ruff --version` under `uv run` locally vs. CI) as a follow-up — do not assume this task closed that second possibility.

## Follow-on plans (not in this plan)

- **F2** — per-cycle run-journal + metrics (`grail-factory`: new `grail_factory/journal.py`, wired into `run()`).
- **F3** — ADR-0010 authorizing the human-gated meta-loop + reconcile DOC-012 auto-merge wording (`grail` docs).
- **F4** — the read-only Retro step (`grail-factory`: `retro` role schema in `agents.py`, Retro contract in `contracts.py`, `github.create_issue`, wired at end of `run()`), depends on F2 + F3.
