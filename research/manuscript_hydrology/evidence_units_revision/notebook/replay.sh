#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd "$1" && pwd -P)
cd "$root"
cmp "$src/INPUTS.tsv" INPUTS.tsv
python -I -B "$src/cells.py" | cmp - "$src/TRANSCRIPT.txt"
cat "$src/TRANSCRIPT.txt"
