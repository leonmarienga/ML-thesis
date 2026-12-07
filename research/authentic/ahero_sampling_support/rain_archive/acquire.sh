#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c PRE_OUTCOME.sha256
mkdir -p metadata bytes
stamp=$(date -u +%FT%TZ)
ledger="metadata/acquisition-${stamp//:/}.tsv"
printf 'key\tstatus\tbytes\tsha256\tacquired_utc\tlast_modified\tretry_after\n' > "$ledger"
stop=0
while IFS=$'\t' read -r key kind cycle day url; do
  [[ "$key" != key ]] || continue
  if [[ "$stop" = 1 ]]; then
    printf '%s\tnot_requested_after_429\t0\tNA\tNA\tNA\tNA\n' "$key" >> "$ledger"; continue
  fi
  [[ ! -e bytes/$key.tif ]]
  p="metadata/$key-${stamp//:/}"
  rc=0
  code=$(curl --location --silent --show-error --connect-timeout 12 --max-time 100 --max-filesize 80000000     -D "$p.headers" -o "$p.body" -w '%{http_code}' "$url" 2>"$p.stderr") || rc=$?
  last=$(grep -i '^last-modified:' "$p.headers" | tail -1 | cut -d: -f2- | tr -d '\r' | sed 's/^ *//' || :)
  retry=$(grep -i '^retry-after:' "$p.headers" | tail -1 | cut -d: -f2- | tr -d '\r' | sed 's/^ *//' || :)
  now=$(date -u +%FT%TZ)
  if [[ "$rc" = 0 && "$code" = 200 ]]; then
    sig=$(head -c4 "$p.body" | od -An -v -tx1 | tr -d ' \n')
    if [[ "$sig" = 49492a00 || "$sig" = 4d4d002a || "$sig" = 49492b00 || "$sig" = 4d4d002b ]]; then
      mv "$p.body" "bytes/$key.tif"
      printf '%s\t200_tiff\t%s\t%s\t%s\t%s\t%s\n' "$key" "$(stat -c%s "bytes/$key.tif")" "$(sha256sum "bytes/$key.tif" | cut -d' ' -f1)" "$now" "${last:-NA}" "${retry:-NA}" >> "$ledger"
    else
      printf '%s\t200_non_tiff\t0\tNA\t%s\t%s\t%s\n' "$key" "$now" "${last:-NA}" "${retry:-NA}" >> "$ledger"
    fi
  else
    printf '%s\thttp_%s_curl_%s\t0\tNA\t%s\t%s\t%s\n' "$key" "$code" "$rc" "$now" "${last:-NA}" "${retry:-NA}" >> "$ledger"
  fi
  [[ "$code" != 429 ]] || stop=1
  sleep 2
done < OBJECTS.tsv
cat "$ledger"
