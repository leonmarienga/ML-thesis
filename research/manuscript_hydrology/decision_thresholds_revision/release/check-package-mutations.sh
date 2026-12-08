#!/usr/bin/env bash
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
prior=$(realpath "$1")
stage=$(realpath "$2")
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
check_denied() {
  local label=$1 expected=$2
  if python -B -I -S "$code/package_review.py" "$prior" "$scratch/stage" "$scratch/rejected.zip" >"$scratch/err" 2>&1; then
    echo "Accepted forbidden stage: $label" >&2; return 1
  fi
  grep -Fq "$expected" "$scratch/err"
  test ! -e "$scratch/rejected.zip"
  printf '%s rejected\n' "$label"
}
cp -r "$stage" "$scratch/stage"
printf '\ncorrupt\n' >> "$scratch/stage/READ_FIRST.txt"
check_denied changed_allowed_file 'AssertionError: READ_FIRST.txt'
cp "$stage/READ_FIRST.txt" "$scratch/stage/READ_FIRST.txt"
printf 'extra\n' > "$scratch/stage/unapproved.txt"
check_denied extra_file 'unexpected staged roster'
