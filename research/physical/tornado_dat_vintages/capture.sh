#!/usr/bin/env bash
set -euo pipefail
pids=()
while IFS=$'\t' read -r file url; do
  test "$file" = file && continue
  (curl -fsSL -w "%{http_code}\n" --max-time 25 -D "$file.headers" "$url" -o "$file" > "$file.status") &
  pids+=("$!")
done < SOURCES.tsv
for pid in "${pids[@]}"; do wait "$pid" || true; done
