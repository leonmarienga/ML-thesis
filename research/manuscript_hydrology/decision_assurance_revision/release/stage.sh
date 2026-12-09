#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
prior=$(realpath "$1")
stage=$(realpath -m "$2")
test ! -e "$stage"
mkdir -p "$stage/decision-assurance"/{evidence,formatted,reader} "$stage"/{reader-build,demo-checks}
s="$stage/decision-assurance"
stem=Thesis_Decision_Assurance_Revision
cp "../word/first/$stem.docx" "../word/first/$stem.pdf" "$stage/"
cp ../integrated.md "$stage/Manuscript_Source.md"
cp ../reader/reader.html "$stage/reading-copy.html"
cp ../word/FORMAT.json "$stage/format-receipt.json"
cp THESIS_COMPLETION_CHECKLIST.md "$stage/"
cp READ_FIRST.txt "$stage/"
cp reader-readme.txt "$stage/reader-build/README.txt"
cp demo-readme.txt "$stage/demo-checks/README.txt"
cp ../integration/{CHECK.json,DECISION_ASSURANCE.patch,INSERTIONS.md,PARENT_CHAIN.tsv,RECEIPTS.tsv,REPORT.md,build.py,verify.py} "$s/"
cp EVIDENCE_PINS.tsv adapt_replay.py clean-reader.sh smoke-demos.cjs "$s/"
cp evidence/E??.md "$s/evidence/"
cp ../reader/{adapt.py,verify.py,browser.cjs,mutate.py,REPORT.md,CONTENT.json,BROWSER.json,MUTATIONS.json,PARENT_BUILDER.tsv,resources.json} "$s/reader/"
cp ../word/{adapt.py,verify.py,compare.py,visual.py,render.sh,PARENT_WORD_CHAIN.tsv,REPORT.md,FORMAT.json,REBUILD.json} "$s/formatted/"
unzip -p "$prior" Manuscript_Source.md > "$s/parent.md"
cmp ../current.md "$s/parent.md"
unzip -p "$prior" replay-portable.py > "$s/prior-replay.py"
python3 -B -I -S adapt_replay.py "$s/prior-replay.py" "$stage/replay-portable.py"
