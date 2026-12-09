#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
work=$(realpath -m "$2")
mkdir "$work"
cd "$root"
r=evidence/research/manuscript_hydrology
here=joint-baseline
python -I -B "$r/decision_record_revision/build.py" Manuscript_Source.md "$work/decision-record.md"
python -I -B "$r/joint_baseline_revision/build.py" "$work/decision-record.md" "$work/joint-baseline.md"
cmp "$here/Manuscript_Source.md" "$work/joint-baseline.md"
pandoc -f markdown -t json "$work/decision-record.md" > "$work/parent.json"
pandoc -f markdown -t json "$work/joint-baseline.md" > "$work/current.json"
python -I -B "$r/joint_baseline_revision/verify.py" "$work/parent.json" "$work/current.json"
bash "$r/joint_baseline_revision/preview.sh" "$work/joint-baseline.md" \
   evidence/research/followup_20261128/manuscript_integrated_arrival/edition "$work/reading-copy.html"
cmp "$here/reading-copy.html" "$work/reading-copy.html"
b="$r/joint_baseline_revision/notebook"
python -I -B "$b/build.py" "$work/T27.ipynb"
cmp "$b/T27.ipynb" "$work/T27.ipynb"
(cd evidence; python -I -B "${b#evidence/}/cells.py") > "$work/T27.txt"
cmp "$b/TRANSCRIPT.txt" "$work/T27.txt"
cat "$work/T27.txt"
