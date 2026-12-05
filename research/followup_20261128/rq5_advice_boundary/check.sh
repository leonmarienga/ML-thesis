#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
scorer="${1:-../rq5_common_score/score_dispatch.py}"
printf '%s  %s\n' 'e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f' "$scorer" | sha256sum -c - >&2
scratch=$(mktemp -d)
trap 'rm -r "$scratch"' EXIT
cp gateway.py verify.py "$scratch"
cp "$scorer" "$scratch/score_dispatch.py"
(cd "$scratch"; python -B -I -S -c 'import sys,runpy;sys.path.insert(0,".");runpy.run_path("verify.py")') | cmp CHECK.txt -
cat CHECK.txt
