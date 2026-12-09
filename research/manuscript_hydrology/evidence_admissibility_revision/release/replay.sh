#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
work=$(realpath -m "$2")
mkdir "$work"
cd "$root"
r=evidence/research/manuscript_hydrology/evidence_admissibility_revision
art=evidence-admissibility
bash joint-baseline/replay.sh "$root" "$work/parent"
python -I -B "$r/build.py" "$work/parent/joint-baseline.md" "$work/admissibility.md"
cmp "$art/Manuscript_Source.md" "$work/admissibility.md"
pandoc -f markdown -t json "$work/admissibility.md" > "$work/current.json"
python -I -B "$r/verify.py" "$work/parent/current.json" "$work/current.json"
bash "$r/preview.sh" "$work/admissibility.md" evidence/research/followup_20261128/manuscript_integrated_arrival/edition "$work/reading-copy.html"
cmp "$art/reading-copy.html" "$work/reading-copy.html"
n="$r/notebook"
python -I -B "$n/build.py" "$work/T28.ipynb"
cmp "$n/T28.ipynb" "$work/T28.ipynb"
(cd evidence; python -I -B "${n#evidence/}/cells.py") > "$work/T28.txt"
cmp "$n/TRANSCRIPT.txt" "$work/T28.txt"
cat "$work/T28.txt"
