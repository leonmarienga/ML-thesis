#!/usr/bin/env bash
set -euo pipefail
pandoc --standalone --embed-resources --mathml --resource-path="$2" \
  --metadata 'title=Evidence Units and Validation | Thesis Review Source' \
  -f markdown -t html5 "$1" -o "$3"
