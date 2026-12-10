#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
work=$(realpath -m "$2")
mkdir "$work"
cd "$root"
r=evidence-units
bash evidence-admissibility/replay.sh "$root" "$work/parent"
python -I -B "$r/build.py" "$work/parent/admissibility.md" "$work/evidence-units.md"
cmp "$r/Manuscript_Source.md" "$work/evidence-units.md"
pandoc -f markdown -t json "$work/evidence-units.md" > "$work/current.json"
python -I -B "$r/verify.py" "$r/stage/evidence" "$work/parent/current.json" "$work/current.json"
bash "$r/preview.sh" "$work/evidence-units.md" evidence/research/followup_20261128/manuscript_integrated_arrival/edition "$work/reading-copy.html"
cmp "$r/reading-copy.html" "$work/reading-copy.html"
n="$r/notebook"
(cd "$n"; sha256sum -c SHA256SUMS) > "$work/notebook-hashes.txt"
python -I -B "$n/build.py" "$work/T29.ipynb"
cmp "$n/T29.ipynb" "$work/T29.ipynb"
bash "$n/replay.sh" "$r/stage" > "$work/T29.txt"
cmp "$n/TRANSCRIPT.txt" "$work/T29.txt"
cat "$work/T29.txt"
