#!/usr/bin/env bash
set -euo pipefail
mask=$(realpath "$1"); bytes=$(realpath "$2")
cd "$(dirname "$0")"
sha256sum -c PRE_OUTCOME.sha256
sha256sum -c PRECISION_GATE.sha256
py=${PYTHON_GDAL:-/usr/bin/python3}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
"$py" -B aggregate.py "$mask" OBJECTS.tsv "$bytes" ACQUISITION.tsv "$w/results.json"
cmp "$w/results.json" RESULTS.json
"$py" -B independent.py "$mask" "$bytes" "$w/results.json" OBJECTS.tsv | cmp - INDEPENDENT.json
"$py" -B test_aggregation.py "$mask" | cmp - TEST.txt
echo 'Area-weighted archived depths, independent replay and synthetic gates matched.'
