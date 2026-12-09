#!/usr/bin/env bash
set -euo pipefail
old=$(realpath "$1")
src=$(realpath "$2")
pins=$(realpath "$3")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -a "$src" "$work/stage"
reject() {
  if python3 -B -I -S package.py "$old" "$work/stage" "$pins" "$work/refused.zip" >"$work/stdout" 2>"$work/stderr"; then
    echo "mutation unexpectedly succeeded" >&2
    exit 1
  fi
  test ! -e "$work/refused.zip"
  grep -q 'AssertionError' "$work/stderr"
}
printf '\n' >> "$work/stage/decision-assurance/evidence/E01.md"
reject
echo 'Changed allowlisted evidence: refused before ZIP write.'
cp "$src/decision-assurance/evidence/E01.md" "$work/stage/decision-assurance/evidence/E01.md"
printf 'unplanned\n' > "$work/stage/UNPLANNED.txt"
reject
echo 'Extra staged file: refused before ZIP write.'
