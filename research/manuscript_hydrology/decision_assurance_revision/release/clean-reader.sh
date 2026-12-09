#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
stage=$(realpath "$2")
cd "$root"
a=decision-assurance
py=${CODEX_PRIMARY_RUNTIME_PYTHON:-python3}
"$py" -B -I -S reader-build/adapt_html.py reader-build/build_parent.py "$stage/synthesis.py"
"$py" -B -I -S reader-build/adapt_clock_html.py "$stage/synthesis.py" "$stage/clock.py"
"$py" -B -I -S reader-build/adapt_sampling_html.py "$stage/clock.py" "$stage/sampling.py"
"$py" -B -I -S reader-build/adapt_reader.py "$stage/sampling.py" "$stage/fixture.py"
"$py" -B -I -S reader-build/thresholds/adapt_reader.py "$stage/fixture.py" "$stage/thresholds.py"
"$py" -B -I -S "$a/reader/adapt.py" "$stage/thresholds.py" "$stage/assurance.py"
"$py" -B -I -S "$stage/thresholds.py" "$a/parent.md" evidence reader-build/resources.json "$stage/parent.html" > "$stage/PRIOR_READER.json"
"$py" -B -I -S "$stage/assurance.py" Manuscript_Source.md evidence reader-build/resources.json "$stage/reader.html" > "$stage/CLEAN_READER.json"
cmp reading-copy.html "$stage/reader.html"
"$py" -B "$a/reader/verify.py" "$stage/parent.html" "$stage/reader.html" "$a/RECEIPTS.tsv" > "$stage/CLEAN_CONTENT.json"
cmp "$a/reader/CONTENT.json" "$stage/CLEAN_CONTENT.json"
node "$a/reader/browser.cjs" "$PWD/reading-copy.html" > "$stage/CLEAN_BROWSER.json"
node "$a/smoke-demos.cjs" "$PWD" > "$stage/CLEAN_DEMOS.json"
