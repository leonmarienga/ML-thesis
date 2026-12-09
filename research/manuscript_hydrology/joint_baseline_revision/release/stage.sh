#!/usr/bin/env bash
set -euo pipefail
base=$(realpath "$1")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out/joint-baseline"
h="$out/joint-baseline"
cp READ_FIRST.txt "$out/"
cp replay.sh GIT_PINS.tsv THESIS_COMPLETION_CHECKLIST.md "$h/"
test "$(git hash-object "$h/THESIS_COMPLETION_CHECKLIST.md")" = 8714f9855e658f4ff956dfd234d838b56f500bbe
cp "$base/joint-baselines-source/first.md" "$h/Manuscript_Source.md"
cp "$base/joint-baselines-source/preview.html" "$h/reading-copy.html"
cp "$base/joint-baselines-word/first/"Thesis_Joint_Baseline_Revision.{docx,pdf} "$h/"
cp "$base/joint-baselines-word/FORMAT.json" "$h/format-receipt.json"
while IFS=$'\t' read -r digest relative local_path; do
  test "$(git hash-object "$base/$local_path")" = "$digest" || { echo "Mismatch: $local_path" >&2; exit 1; }
  mkdir -p "$out/evidence/$(dirname "$relative")"
  cp "$base/$local_path" "$out/evidence/$relative"
done < GIT_PINS.tsv
