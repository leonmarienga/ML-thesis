#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
gateway="${1:-../rq5_advice_boundary/gateway.py}"
scorer="${2:-../rq5_common_score/score_dispatch.py}"
printf "%s  %s\n" 691b274ba5c30890d1c78879e8d4360f7387bb3bf26cccdcd693b0753aa1d4ca "$gateway" e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f "$scorer" | sha256sum -c - >&2
sha256sum -c PROTOCOL.sha256 >&2
scratch=$(mktemp -d)
trap "rm -rf -- \"$scratch\"" EXIT
cp storage.py verify.py "$scratch/"
cp "$gateway" "$scratch/gateway.py"
cp "$scorer" "$scratch/score_dispatch.py"
(cd "$scratch"; python -B -I -S -c "import sys,runpy;sys.path.insert(0,\".\");runpy.run_path(\"verify.py\",run_name=\"__main__\")")
