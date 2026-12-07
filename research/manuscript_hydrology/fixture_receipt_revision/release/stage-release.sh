#!/usr/bin/env bash
set -euo pipefail
work=$(realpath "$1")
prior=$(realpath "$2")
out=$(realpath -m "$3")
cd "$work"
mkdir "$out"
mkdir -p "$out/fixture-revision/evidence" "$out/reader-build" "$out/reviewer-exhibit"
n=Thesis_Reference_Sensitivity_And_Durable_Review
cp "formatted/$n.docx" "formatted/$n.pdf" "$out/"
cp revised.md "$out/Manuscript_Source.md"
cp reading-copy.html "$out/"
cp formatted/THESIS_COMPLETION_CHECKLIST.md "$out/"
cp formatted/FORMAT.json "$out/format-receipt.json"
cp release/READ_FIRST.txt "$out/"
cp {build.py,verify.py,INSERTIONS.md,SOURCES.tsv,REPORT.md,FIXTURE_RECEIPTS.patch,CHECK.json} "$out/fixture-revision/"
cp evidence/{rain.json,clock.md,gao.json,storage.json,requests.json,browser.json} "$out/fixture-revision/evidence/"
cp formatted/{BUILD.json,REBUILD.json,VISUAL.json} "$out/fixture-revision/"
cp {adapt_reader.py,check_reader.cjs,READER.json,BROWSER.json} "$out/reader-build/"
cp ../../rq5-storage-viewer/proof/hybrid-{1180,360}.png "$out/reviewer-exhibit/"
unzip -p "$prior" Manuscript_Source.md > "$out/fixture-revision/parent.md"
cmp parent.md "$out/fixture-revision/parent.md"
unzip -p "$prior" replay-portable.py > "$out/fixture-revision/replay-parent.py"
cp release/adapt_replay.py "$out/fixture-revision/"
python -B -I -S release/adapt_replay.py "$out/fixture-revision/replay-parent.py" "$out/replay-portable.py"
cat > "$out/reader-build/README.txt" <<'EOF'
Run from the extracted archive root with Python and Pandoc:
  scratch=$(mktemp -d)
  python -B -I -S reader-build/adapt_html.py reader-build/build_parent.py "$scratch/synthesis.py"
  python -B -I -S reader-build/adapt_clock_html.py "$scratch/synthesis.py" "$scratch/clock.py"
  python -B -I -S reader-build/adapt_sampling_html.py "$scratch/clock.py" "$scratch/sampling.py"
  python -B -I -S reader-build/adapt_reader.py "$scratch/sampling.py" "$scratch/new.py"
  python -B -I -S "$scratch/new.py" Manuscript_Source.md evidence reader-build/resources.json "$scratch/reader.html"
  cmp reading-copy.html "$scratch/reader.html"

Optional browser check with Playwright Core and Chromium:
  CHROMIUM_PATH=/path/to/chromium node reader-build/check_reader.cjs "$PWD/reading-copy.html"

Word and PDF rebuild records are in the GitHub repo under
research/manuscript_hydrology/fixture_receipt_revision/formatted/.
EOF
cat > "$out/reviewer-exhibit/README.txt" <<'EOF'
FICTIONAL WORKFLOW EXHIBIT (static screenshots, not a runnable app)

Open hybrid-1180.png for the desktop view or hybrid-360.png for the mobile
view. These show the same scripted hybrid review exercise; its calculations
are illustrative. There is no live dispatch, deployed identity or human study.

The in-process test harness and exact archived screenshot receipts are at:
https://github.com/leonmarienga/ML-thesis/tree/09b969194d82306243869f6a7e5c22ce0a7a3a87/research/followup_20261128/rq5_storage_viewer
EOF
