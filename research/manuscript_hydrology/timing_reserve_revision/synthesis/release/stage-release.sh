#!/usr/bin/env bash
# Stage only the Appendix V roster; preserve previous demos through the base ZIP.
set -euo pipefail
D=$(realpath "$1")
R=$(realpath "$2")
ST=$(realpath -m "$3")
L=$(cd "$(dirname "$0")" && pwd)
F=$D/synthesis/formatted
test ! -e "$ST"
mkdir -p "$ST"/{appendix-v/notebook,appendix-v/synthesis,demo-checks,reader-build}
cp "$F"/output/*.{pdf,docx} "$ST/"
cp "$F/FORMAT.json" "$ST/format-receipt.json"
cp "$F/THESIS_COMPLETION_CHECKLIST.md" "$ST/"
cp "$D/synthesis/revised.md" "$ST/Manuscript_Source.md"
cp "$L"/{READ_FIRST.txt,replay-portable.py,reading-copy.html} "$ST/"
cp "$L/browser.cjs" "$ST/demo-checks/check-reading-copy.cjs"
cp "$L/adapt_html.py" "$ST/reader-build/"
cp "$L/reader-guide.txt" "$ST/reader-build/README.txt"
cp "$R/release/build_html.py" "$ST/reader-build/build_parent.py"
cp "$R/formatted/resources.json" "$ST/reader-build/"
cp "$D"/{integrate.py,EVIDENCE.tsv,METHODS.md,RESULTS.md,DISCUSSION.md,CONCLUSION.md,APPENDIX.md,TIMING_RESERVE.patch,parent.md} "$ST/appendix-v/"
cp -r "$D/evidence" "$ST/appendix-v/source-stage"
cp "$D/synthesis"/{consolidate.py,CHAPTER_6.md,CONCLUSION.patch,parent.md,TRACE.tsv} "$ST/appendix-v/synthesis/"
cp "$D/notebook"/{README.md,MANIFEST.tsv,execute.py,make_notebook.py,Appendix_V.ipynb,Appendix_V.executed.ipynb,verification.txt} "$ST/appendix-v/notebook/"
cp -r "$D/notebook/stage" "$ST/appendix-v/notebook/"
