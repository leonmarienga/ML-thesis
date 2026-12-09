#!/usr/bin/env bash
set -euo pipefail
base=$(realpath "$1")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out/evidence-admissibility"
h="$out/evidence-admissibility"
cp READ_FIRST.txt "$out/"
cp replay.sh GIT_PINS.tsv THESIS_COMPLETION_CHECKLIST.md "$h/"
test "$(git hash-object "$h/THESIS_COMPLETION_CHECKLIST.md")" = e586a7e50830a07c96f3bb89188301e0114e62ed
cp "$base/source-admissibility/first.md" "$h/Manuscript_Source.md"
cp "$base/source-admissibility/preview.html" "$h/reading-copy.html"
cp "$base/admissibility-word/first/"Thesis_Evidence_Admissibility_Revision.{docx,pdf} "$h/"
cp "$base/admissibility-word/FORMAT.json" "$h/format-receipt.json"
while IFS=$'\t' read -r digest relative local_path; do
  test "$(git hash-object "$base/$local_path")" = "$digest" || { echo "Mismatch: $local_path" >&2; exit 1; }
  mkdir -p "$out/evidence/$(dirname "$relative")"
  cp "$base/$local_path" "$out/evidence/$relative"
done < GIT_PINS.tsv
