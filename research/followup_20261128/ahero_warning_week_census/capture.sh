#!/usr/bin/env bash
set -euo pipefail
api=https://stac.eodc.eu/api/v1/search
window=2026-03-18T00:00:00Z/2026-03-25T00:00:00Z
for which in study bridge; do
  if [ "$which" = study ]; then bbox=34.909,-0.184,34.933,-0.160; save=search.json
  else bbox=34.9207,-0.1725,34.9211,-0.1721; save=bridge-query.json
  fi
  curl --fail --silent --show-error --location --max-time 20 -G "$api" \
   --data-urlencode collections=GFM --data-urlencode "bbox=$bbox" \
   --data-urlencode "datetime=$window" --data-urlencode limit=100 -o "$save"
done
mkdir -p full
while IFS=$'\t' read -r key layer url; do
  case "$url" in https://data.eodc.eu/collections/*) ;; *) exit 3;; esac
  test "$key" != "" && test "$layer" != ""
  curl --fail --silent --show-error --location --max-time 45 --max-filesize 10000000 \
   "$url" -o "full/$key-$layer.tif"
done < ASSETS.tsv
