#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$1" && pwd)
out=$(realpath -m "$2")
cd "$repo"
test "$(git hash-object 'research/manuscript_hydrology/post_t42_integrated/Manuscript_Source.md')" = 'c3d975a37ef78b0d6ddc19e190370fffebbb77df'
test "$(git hash-object 'research/synthetic/rainfall_coarsening/summary.json')" = 'b01cd7ab60df9328302c5e5b581b93612b4f8bcc'
test "$(git hash-object 'research/synthetic/signed_target_revision/results.json')" = '31e71d36441413888a16083e7afecb6198830898'
test "$(git hash-object 'research/prototype/map_topology_vintage/summary.json')" = 'f553c9033f195cafff52721c8ef087c087a8c6fb'
test "$(git hash-object 'research/physical/uscrn_helene_subhour/results.json')" = '94f6712544af52ecd378d775adb7fc7d6fa9e7d8'
test "$(git hash-object 'research/physical/reynolds_phase_gate/results.json')" = '72dbf6184ee54f89b6c14a7ca0294ccfb96e30d8'
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
copy() { local to=$1; shift; mkdir -p "$tmp/$to"; for f; do cp "$to/$f" "$tmp/$to/$f"; done; }
copy research/synthetic/rainfall_coarsening PROTOCOL.md PROTOCOL_LOCK.txt REPORT.md SHA256SUMS study.py summary.json verify.py ledger.csv.gz
copy research/synthetic/signed_target_revision SHA256SUMS replay.py audit.mjs results.json
copy research/prototype/map_topology_vintage SHA256SUMS replay.py audit.py ledger.csv summary.json
copy research/physical/uscrn_helene_subhour verify.py positive_prefix.txt results.json
copy research/physical/uscrn_helene_vintages yearly_extract.csv
copy research/physical/reynolds_phase_gate phase_bounds.py results.json
(cd "$tmp/research/synthetic/rainfall_coarsening"; sha256sum -c SHA256SUMS >&2; python -IB study.py >&2; python -IB verify.py | cmp - summary.json; gzip -dc ledger.csv.gz | cmp - ledger.csv)
(cd "$tmp/research/synthetic/signed_target_revision"; sha256sum -c SHA256SUMS >&2; python -IB replay.py >&2; node audit.mjs >&2; sha256sum -c SHA256SUMS >&2)
(cd "$tmp/research/prototype/map_topology_vintage"; sha256sum -c SHA256SUMS >&2; python -IB replay.py >&2; python -IB audit.py >&2; sha256sum -c SHA256SUMS >&2)
(cd "$tmp/research/physical/uscrn_helene_subhour"; python -IB verify.py | cmp - results.json)
(cd "$tmp/research/physical/reynolds_phase_gate"; python -IB phase_bounds.py | cmp - results.json)
parent=research/manuscript_hydrology/post_t42_integrated/Manuscript_Source.md
test ! -e "$out"
{ cat "$parent"; printf '\n'; cat "$here/APPENDIX_W.md"; } > "$out"
cmp -n "$(wc -c < "$parent")" "$parent" "$out"
printf 'Five clean scoped replays passed. Parent bytes preserved.\n'
printf 'Successor SHA-256: '; sha256sum "$out" | cut -d ' ' -f1
