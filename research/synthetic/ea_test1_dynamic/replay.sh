#!/usr/bin/env bash
set -euo pipefail
test "$#" -eq 1
sha256sum -c protocol.sha256
python3 -I -B prepare.py "$1" > bed-new.json
cmp bed-receipt.json bed-new.json
g++ -std=c++17 -O2 -fno-fast-math -Wall -Wextra solve.cpp -o solve
for x in '2 0.4' '2 0.2' '10 1.0' '10 0.5'; do
  read -r dx step <<< "$x"
  f="run-$dx-$step.csv"
  ./solve "bed-$dx.txt" "$step" > "$f"
  gzip -dc "$f.gz" | cmp - "$f"
done
python3 -I -S verify.py | cmp - summary.json
echo 'Four exact trajectories, mass audits and comparison receipt matched'
