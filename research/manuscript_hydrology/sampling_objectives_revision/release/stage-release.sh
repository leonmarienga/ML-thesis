#!/usr/bin/env bash
set -euo pipefail
work=$(realpath "$1")
prior=$(realpath "$2")
out=$(realpath -m "$3")
cd "$work"
mkdir "$out"
mkdir -p "$out/sampling-revision" "$out/provenance/gauge-and-allocation" "$out/reader-build"
n=Thesis_Gauge_Sampling_And_Allocation_Objectives
cp "formatted/$n.docx" "formatted/$n.pdf" "$out/"
cp revised.md "$out/Manuscript_Source.md"
cp reader/reading-copy.html "$out/"
cp THESIS_COMPLETION_CHECKLIST.md "$out/"
cp formatted/FORMAT.json "$out/format-receipt.json"
cp release/READ_FIRST.txt "$out/"
cp {build.py,verify.py,INSERTIONS.md,SOURCES.tsv,REPORT.md,SAMPLING_OBJECTIVES.patch,SHA256SUMS,CHECK.json} "$out/sampling-revision/"
cp formatted/SAMPLING_CHECK.json formatted/VISUAL.json "$out/sampling-revision/"
cp reader/{adapt_sampling_html.py,check_content.py,BUILD.json,CONTENT.json,UA.json} "$out/reader-build/"
cp release/source-reports/* "$out/provenance/gauge-and-allocation/"
unzip -p "$prior" Manuscript_Source.md > "$out/sampling-revision/parent.md"
unzip -p "$prior" replay-portable.py > "$out/sampling-revision/replay-parent.py"
cp release/adapt_replay.py "$out/sampling-revision/"
python -B -I -S release/adapt_replay.py "$out/sampling-revision/replay-parent.py" "$out/replay-portable.py"
cat > "$out/reader-build/README.txt" <<'EOF'
Run from the extracted archive root:
  scratch=$(mktemp -d)
  python -B -I -S reader-build/adapt_html.py reader-build/build_parent.py "$scratch/synthesis.py"
  python -B -I -S reader-build/adapt_clock_html.py "$scratch/synthesis.py" "$scratch/clock.py"
  python -B -I -S reader-build/adapt_sampling_html.py "$scratch/clock.py" "$scratch/new.py"
  python -B -I -S "$scratch/new.py" Manuscript_Source.md evidence reader-build/resources.json "$scratch/reader.html"
  cmp reading-copy.html "$scratch/reader.html"

With Playwright Core and Chromium:
  node demo-checks/check-reading-copy.cjs "$PWD/reading-copy.html"

The reader itself does not need the internet. External source links may.
Word and PDF rebuild instructions are in the GitHub repo under
research/manuscript_hydrology/sampling_objectives_revision/formatted/.
EOF
cat > "$out/provenance/gauge-and-allocation/README.md" <<'EOF'
# Added research evidence

These five unmodified reports are pinned by commit and Git blob in SOURCE_INDEX.tsv.
They are evidence summaries, not new stage/receipt records or raw experiment tables.
Internal relative links in the copied reports refer to the original GitHub directories
listed in the index. The source manuscript provides clickable pinned links.

The Cedar Rapids quarter is a fixed-window, sampled negative control. Skagit is a
selected positive control: qualified readings and gaps constrain the interpretation.
The allocation comparison is fictional, not observed service to people.
EOF
