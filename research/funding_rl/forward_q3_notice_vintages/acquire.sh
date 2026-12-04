#!/usr/bin/env bash
set -euo pipefail
pids=()
while IFS=$'\t' read -r name day doc; do
    test "$name" = document && continue
    curl -fsS --max-time 25 "https://www.govinfo.gov/content/pkg/FR-$day/html/$doc.htm" -o "$name.html" &
    pids+=("$!")
done < SOURCES.tsv
for pid in "${pids[@]}"; do wait "$pid"; done
