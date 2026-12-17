#!/usr/bin/env bash
# Aggregated verification run by the Stop harness hook and (later) CI.
# Grows with the toolchain: documentation checks now; formatting, typing,
# tests, and module-boundary checks activate automatically as they land.
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
fail=0

echo "[agent-verify] documentation consistency"
bash scripts/check-docs.sh || fail=1

# --- The checks below are dormant until their tooling exists in the repo. ---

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
