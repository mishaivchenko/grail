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
