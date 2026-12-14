#!/usr/bin/env bash
set -euo pipefail
# Usage: build.sh exact-T33.docx exact-T33.md exact-T42.md new-output-dir
d=$(cd -- "$(dirname -- "$0")" && pwd)
py=${CODEX_PRIMARY_RUNTIME_PYTHON:?}
export PATH="${CODEX_PRIMARY_RUNTIME:?}/dependencies/bin/override:$PATH"
dest=$(realpath -m -- "$4")
mkdir -- "$dest"
for run in first second; do
 mkdir -- "$dest/$run"
 "$py" -I "$d/format.py" "$1" "$2" "$3" "$dest/$run/parts" "$dest/$run/Thesis_T42.docx"
 soffice -env:UserInstallation="file://$dest/$run/profile" --headless --convert-to pdf:writer_pdf_Export --outdir "$dest/$run" "$dest/$run/Thesis_T42.docx" >"$dest/$run/render.log" 2>&1
done
"$py" -I "$d/verify_native.py" "$1" "$dest/first/Thesis_T42.pdf" "$dest/second/Thesis_T42.pdf" >"$dest/FORMAT.json"
cat "$dest/FORMAT.json"
