#!/usr/bin/env bash
# Replay the extracted review ZIP offline. Pass extracted root, notebook Python, and Chromium.
set -euo pipefail
root=$(realpath "$1"); notebook_python="$2"
export THESIS_CHROMIUM="$3" CHROMIUM_PATH="$3"
recipe=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$root"
sha256sum -c SHA256SUMS >/dev/null
(cd notebook; "$notebook_python" -IB -Xfrozen_modules=off build.py --check | cmp TRANSCRIPT.txt -)
python -IB supplement/verify_stage.py evidence | cmp supplement/REPLAY.json -
(cd prototype; python -B test_browser.py upstream.html viewer.html "$THESIS_CHROMIUM" "$tmp/route.json" | cmp VERIFICATION.txt -; cmp EXAMPLE.json "$tmp/route.json")
(cd evidence/research/prototype/paired_service_view
  fx=../../synthetic/paired_household_service/results.json
  python -IB build.py "$fx" "$tmp/Viewer.html"
  cmp Viewer.html "$tmp/Viewer.html"
  # Space real download gestures as in manual review; compare every downloaded byte after JSON parsing.
  sed '/with page.expect_download() as got:/i\            page.wait_for_timeout(650)' check_browser.py > "$tmp/check_service_paced.py"
  python -B "$tmp/check_service_paced.py" "$fx" Viewer.html | cmp CHECK.txt -
)
python -IB evidence/research/funding_rl/fiona_cop_late/verify.py
python -IB "$recipe/check_landing.py" "$root"
printf '%s\n' 'Fresh review package replays matched.'
