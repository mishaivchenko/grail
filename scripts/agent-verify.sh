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
