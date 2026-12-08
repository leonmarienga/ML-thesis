#!/usr/bin/env bash
set -euo pipefail
# Inputs: canonical formatting scripts, source and exact sealed package's extracted assets.
fmt=$(cd "$(dirname "$0")" && pwd)
orig=$(realpath "$1")
source=$(realpath "$2")
assets=$(realpath "$3")
anchor=$(realpath "$4")
out=$(realpath -m "$5")
mkdir -p "$out"
if test -e "$out/Thesis_Evidence_Thresholds_Revision.docx"; then echo 'Use an empty output directory' >&2; exit 74; fi
libre=${LIBREOFFICE_WRITER:-/opt/codex/runtimes/codex-primary-runtime/dependencies/native/libreoffice-headless/libreoffice/program/soffice}
py=${CODEX_PRIMARY_RUNTIME_PYTHON:-python}
export HOME="$out/home" XDG_CACHE_HOME="$out/cache"
mkdir -p "$HOME" "$XDG_CACHE_HOME"
"$py" -I -S "$fmt/adapt_word.py" "$orig" "$out/build_word.py"
"$py" "$out/build_word.py" "$assets/evidence" "$source" "$assets/reader-build/resources.json" "$out/unanchored.docx" > "$out/BUILD.json"
name=Thesis_Evidence_Thresholds_Revision
"$py" "$anchor" "$out/unanchored.docx" "$out/$name.docx" > "$out/ANCHORS.txt"
"$libre" -env:UserInstallation="file://$out/profile" --headless --convert-to pdf:writer_pdf_Export --outdir "$out" "$out/$name.docx" > "$out/EXPORT.log" 2>&1
test -s "$out/$name.pdf"
