#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
parent=$(realpath "$1")
repo=$(realpath "$2")
native=$(realpath "$3")
source=$(realpath "$4")
out=$(realpath -m "$5")
prior="$repo/research/manuscript_hydrology/mission_visibility_revision"
revision="$repo/research/manuscript_hydrology/assessment_support_revision"
test ! -e "$out"
d="$out/assessment-support"
mkdir -p "$d"/{previous-source,source,notebook}
cp "$here/READ_FIRST.txt" "$out/"
cp "$here/reader.py" "$here/replay.sh" "$d/"
for f in METHODS.md RESULTS.md DISCUSSION.md CONCLUSION.md integrate.py; do
  cp "$prior/$f" "$d/previous-source/"
  cp "$revision/$f" "$d/source/"
done
cp "$revision/verify_structure.py" "$revision/EVIDENCE.tsv" "$d/source/"
cp "$source/Manuscript_Source.md" "$d/"
cp "$native/Thesis_Evidence_Support_and_Oversight.pdf" "$native/Thesis_Evidence_Support_and_Oversight.docx" "$d/"
cp "$revision/formatted/FORMAT.json" "$d/"
n="$revision/notebook"
for f in T30_T31.ipynb T30_T31.executed.ipynb REPORT.md cells.py build.py stage.py execute.py INPUTS.tsv TRANSCRIPT.txt; do cp "$n/$f" "$d/notebook/"; done
cp -r "$n/evidence" "$d/notebook/"
python -I -B "$here/reader.py" "$source/raw.html" "$parent" "$parent/SHA256SUMS" "$d/reading-copy.html"
(cd "$out"; sha256sum -c "$here/OVERLAY.sha256")
