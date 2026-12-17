#!/usr/bin/env bash
# Deterministic documentation-consistency checks for Grail.
# Catches mechanical doc drift (ADR index vs files, broken relative links).
# Pure bash + grep/sed; no third-party dependencies. Exit non-zero on any drift.
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"

errors=0
err() { echo "  ✗ $*"; errors=$((errors + 1)); }

adr_dir="docs/adr"
index="$adr_dir/README.md"

echo "[check-docs] ADR index consistency"
if [ ! -f "$index" ]; then
  err "ADR index $index is missing"
else
  for f in "$adr_dir"/[0-9][0-9][0-9][0-9]-*.md; do
    [ -e "$f" ] || continue
    base="$(basename "$f")"
    num="${base:0:4}"
    fstatus="$(sed -nE 's/^- \*\*Status:\*\* *([A-Za-z].*)/\1/p' "$f" | head -n1)"
    row="$(grep -E "^\| *\[?$num" "$index" | head -n1)"
    if [ -z "$row" ]; then
      err "ADR $num ($base) is not listed in $index"
      continue
    fi
    link="$(printf '%s' "$row" | sed -nE 's/^\| *\[[0-9]{4}\]\(([^)]+)\).*/\1/p')"
    istatus="$(printf '%s' "$row" | sed -nE 's/.*\| *([^|]*[^| ]) *\| *$/\1/p')"
    [ "$link" = "$base" ] || err "ADR $num: index link '$link' != file '$base'"
    if [ -z "$fstatus" ]; then
      err "ADR $base has no '- **Status:**' line"
    elif [ "$istatus" != "$fstatus" ]; then
      err "ADR $num status mismatch: index '$istatus' vs file '$fstatus'"
    fi
  done
fi

echo "[check-docs] relative markdown links resolve"
while IFS= read -r mdfile; do
  [ -e "$mdfile" ] || continue
  dir="$(dirname "$mdfile")"
  while IFS= read -r tgt; do
    case "$tgt" in
      http*|\#*|mailto:*) continue ;;
    esac
    path="${tgt%%#*}"
    [ -z "$path" ] && continue
    case "$path" in
      *.md) ;;
      *) continue ;;
    esac
    [ -e "$dir/$path" ] || err "$mdfile links '$tgt' -> missing $dir/$path"
  done < <(grep -oE '\]\(([^)]+)\)' "$mdfile" | sed -E 's/^\]\(//; s/\)$//')
done < <(find docs -name '*.md' -type f 2>/dev/null; ls ./*.md 2>/dev/null)

if [ "$errors" -gt 0 ]; then
  echo "[check-docs] FAILED: $errors problem(s)"
  exit 1
fi
echo "[check-docs] OK"
