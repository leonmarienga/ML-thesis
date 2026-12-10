#!/usr/bin/env bash
set -euo pipefail
builder=$(realpath "$1")
source=$(realpath "$2")
assets=$(realpath "$3")
spec=$(realpath "$4")
anchor=$(realpath "$5")
out=$(realpath -m "$6")
name=$7
test ! -e "$out"
mkdir -p "$out/home" "$out/cache"
py=${CODEX_PRIMARY_RUNTIME_PYTHON:?}
libre=${LIBREOFFICE_WRITER:-/opt/codex/runtimes/codex-primary-runtime/dependencies/native/libreoffice-headless/libreoffice/program/soffice}
export HOME="$out/home" XDG_CACHE_HOME="$out/cache"
"$py" -B "$builder" "$assets" "$source" "$spec" "$out/unanchored.docx" > "$out/BUILD.json"
"$py" -B "$anchor" "$out/unanchored.docx" "$out/$name.docx" > "$out/ANCHORS.txt"
"$libre" -env:UserInstallation="file://$out/profile" --headless --convert-to pdf:writer_pdf_Export --outdir "$out" "$out/$name.docx" > "$out/EXPORT.log" 2>&1
test -s "$out/$name.pdf"
