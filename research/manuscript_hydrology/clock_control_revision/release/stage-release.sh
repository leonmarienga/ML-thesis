#!/usr/bin/env bash
# Inputs: local clock revision dir, local streamflow evidence dir, prior ZIP, new stage path.
set -euo pipefail
D=$(realpath "$1")
S=$(realpath "$2")
O=$(realpath "$3")
T=$(realpath -m "$4")
F="$D/formatted"
L=$(cd "$(dirname "$0")" && pwd)
test ! -e "$T"
mkdir -p "$T"/{reader-build,clock-revision,provenance/nashville,provenance/stawamus}
for ext in docx pdf; do
  cp "$F/output/Thesis_Warning_Clock_And_Gauge_Evidence.$ext" "$T/"
done
cp "$F/FORMAT.json" "$T/format-receipt.json"
cp "$F/CLOCK_CHECK.json" "$T/clock-revision/"
cp "$F/THESIS_COMPLETION_CHECKLIST.md" "$T/"
cp "$D/revised.md" "$T/Manuscript_Source.md"
cp "$D/release/reading-copy.html" "$T/"
cp "$L/adapt_html.py" "$T/reader-build/adapt_clock_html.py"
cp "$L/reader-guide.txt" "$T/reader-build/README.txt"
cp "$L/PROVENANCE.md" "$T/provenance/README.md"
cp "$L/"{READ_FIRST.txt,replay-portable.py} "$T/"
cp "$D/"{build.py,verify.py,CLOCK_CONTROLS.patch,INSERTIONS.md,CHECK.json,REPORT.md} "$T/clock-revision/"
unzip -p "$O" Manuscript_Source.md >"$T/clock-revision/parent.md"
cp "$S/nashville-fixed-cohort/stage_result/"{REPORT.md,STAGE_RESULT.json,ADVISORY_TEXT_CHECK.json,INDEPENDENT_CHECK.json,ARTIFACT_SHA256SUMS} "$T/provenance/nashville/"
cp "$S/stawamus-clock/"{REPORT.md,CHECK.json,gauge.csv} "$T/provenance/stawamus/"
(cd "$T"; sha256sum -c "$L/ADDITIONS_SHA256SUMS")
