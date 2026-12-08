#!/usr/bin/env bash
set -euo pipefail
work=$(realpath "$1"); prior=$(realpath "$2"); out=$(realpath -m "$3")
cd "$work"
mkdir "$out"
mkdir -p "$out"/{thresholds-revision/{evidence,format},reader-build/thresholds,demo-checks}
stem=Thesis_Evidence_Thresholds_Revision
cp "formatted/first/$stem.docx" "formatted/first/$stem.pdf" "$out/"
cp revised.md "$out/Manuscript_Source.md"
cp reader/one/reading-copy.html "$out/"
cp reader/THESIS_COMPLETION_CHECKLIST.md "$out/"
cp formatted/FORMAT.json "$out/format-receipt.json"
cp release/READ_FIRST.txt "$out/"
cp release/reader-readme.txt "$out/reader-build/README.txt"
cp release/demo-readme.txt "$out/demo-checks/README.txt"
cp {build.py,verify.py,INSERTIONS.md,SOURCES.tsv,REPORT.md,EVIDENCE_THRESHOLDS.patch,CHECK.json} "$out/thresholds-revision/"
cp evidence/{funding.json,oig.json,vintage.json,guard.json,commodity.json,proxy.json,clocks.tsv} "$out/thresholds-revision/evidence/"
cp formatted/{REPORT.md,adapt_word.py,render.sh,verify_format.py,compare_rebuild.py,BUILD.json,REBUILD.json,VISUAL.json} "$out/thresholds-revision/format/"
cp reader/{adapt_reader.py,check_reader.cjs,check_content.py,check_mutations.py,BUILD.json,BROWSER.json,CONTENT.json,MUTATIONS.json,REPORT.md,SHA256SUMS} "$out/reader-build/thresholds/"
unzip -p "$prior" Manuscript_Source.md > "$out/thresholds-revision/parent.md"
cmp parent.md "$out/thresholds-revision/parent.md"
unzip -p "$prior" replay-portable.py > "$out/thresholds-revision/replay-parent.py"
cp release/adapt_replay.py "$out/thresholds-revision/"
python -B -I -S release/adapt_replay.py "$out/thresholds-revision/replay-parent.py" "$out/replay-portable.py"
