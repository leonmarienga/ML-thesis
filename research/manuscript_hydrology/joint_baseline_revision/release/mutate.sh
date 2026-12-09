#!/usr/bin/env bash
set -euo pipefail
base="$1"
w=$(mktemp -d)
trap 'rm -r "$w"' EXIT
cp -r stage "$w/stage"
check() {
  (cd "$w/stage"; find . -type f -printf '%P\0' | sort -z | xargs -0 sha256sum) > "$w/manifest"
  if python -I -B package.py "$base" "$w/stage" "$w/manifest" "$w/refused.zip" > "$w/log" 2>&1; then
    echo 'Invalid staged data accepted' >&2; exit 1
  fi
  grep -q 'AssertionError' "$w/log"
  test ! -e "$w/refused.zip"
}
echo changed >> "$w/stage/evidence/research/physical/caldor_nirops_geometry/pairs.csv"
check
cp stage/evidence/research/physical/caldor_nirops_geometry/pairs.csv "$w/stage/evidence/research/physical/caldor_nirops_geometry/pairs.csv"
printf 'x' >> "$w/stage/joint-baseline/THESIS_COMPLETION_CHECKLIST.md"
check
echo 'Rejected changed evidence and checklist despite recomputed staging hashes.'
