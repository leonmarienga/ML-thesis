#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
out=$(realpath -m "$2")
mkdir "$out"
cd "$root"
r=record-range
python -I -B "$r/source/t32/integrate.py" assessment-support/Manuscript_Source.md "$r/source/t32/evidence" "$out/t32.md"
python -I -B "$r/source/t33/integrate.py" "$out/t32.md" "$r/source/t33/evidence" "$out/t33.md"
cmp "$r/Manuscript_Source.md" "$out/t33.md"
pandoc --standalone --embed-resources --mathml \
  --resource-path="evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Record Identity and Measurement Range | Thesis review draft' \
  -f markdown -t html5 "$out/t33.md" -o "$out/raw.html"
python -I -B "$r/prepare_reader.py" "$out/raw.html" "$root" "$out/reading-copy.html"
cmp "$r/reading-copy.html" "$out/reading-copy.html"
