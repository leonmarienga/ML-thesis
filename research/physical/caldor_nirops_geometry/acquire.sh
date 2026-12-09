#!/usr/bin/env bash
# Retrieve only source member ranges. The generated sparse ZIP is not a full archive copy.
set -euo pipefail
url='https://zenodo.org/records/23383592/files/v2026.3.zip?download=1'
total=697419120
lo=694604758
hi=$((total-1))
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
piece() {
  curl --fail --location --silent --show-error --max-time 60 --max-filesize "$(( $2 - $1 + 1 ))" \
    --range "$1-$2" --dump-header "$tmp/$3.hdr" --output "$tmp/$3.bin" "$url"
  tr -d '\r' < "$tmp/$3.hdr" | grep -qiFx "content-range: bytes $1-$2/$total"
  test "$(wc -c < "$tmp/$3.bin")" -eq "$(( $2 - $1 + 1 ))"
  printf '%s  %s\n' "$4" "$tmp/$3.bin" | sha256sum -c
}
piece 0 10000 license 07d6d3897dbe3564a6d475319efec56b8b4d7f9e42c85412dc512a667cef15f8
piece "$lo" "$hi" geometry 54325d8ecd0205f35f6965bfaea572d4474fc06a5609a316635d0f2c6f6696e7
python3 - "$tmp" "$lo" "${1:-sparse-caldor.zip}" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1])
with Path(sys.argv[3]).open('xb') as f:
    f.write((p/'license.bin').read_bytes())
    f.seek(int(sys.argv[2]))
    f.write((p/'geometry.bin').read_bytes())
PY
