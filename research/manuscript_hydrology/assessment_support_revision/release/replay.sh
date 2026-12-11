#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1"); stage=$(realpath -m "$2")
mkdir "$stage"
cd "$root"
r=assessment-support
python -I -B "$r/previous-source/integrate.py" evidence-units/Manuscript_Source.md "$stage/t30.md"
python -I -B "$r/source/integrate.py" "$stage/t30.md" "$stage/t31.md"
cmp "$r/Manuscript_Source.md" "$stage/t31.md"
pandoc -f markdown -t json "$stage/t30.md" > "$stage/t30.json"
pandoc -f markdown -t json "$stage/t31.md" > "$stage/t31.json"
python -I -B "$r/source/verify_structure.py" "$stage/t30.json" "$stage/t31.json"
pandoc --standalone --embed-resources --mathml \
  --resource-path="evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Evidence Support and Oversight | Thesis review draft' \
  -f markdown -t html5 "$stage/t31.md" -o "$stage/raw.html"
python -I -B "$r/reader.py" "$stage/raw.html" "$root" "$r/parent/SHA256SUMS" "$stage/reading-copy.html"
cmp "$r/reading-copy.html" "$stage/reading-copy.html"
python -I -B "$r/notebook/stage.py" "$stage/notebook"
(cd "$stage/notebook"; python -I -B "$root/$r/notebook/cells.py") > "$stage/transcript.txt"
cmp "$r/notebook/TRANSCRIPT.txt" "$stage/transcript.txt"
cat "$stage/transcript.txt"
