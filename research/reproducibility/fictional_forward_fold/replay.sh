#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
w=$(realpath "${1:?supply the exact 20-wheel directory}")
src=$(realpath "${2:?supply the frozen analysis directory}")
lock=$(realpath "${3:-$here/../offline_launch_expanded}")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd "$w" && sha256sum -c "$lock/WHEELS.sha256")
mkdir "$tmp/wheels"
while read -r hash name; do ln -s "$w/$name" "$tmp/wheels/$name"; done < "$lock/WHEELS.sha256"
python3.12 -m venv "$tmp/venv"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PROJ_NETWORK=OFF
export OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES=X86_V4,AVX512_ICL,AVX512_SPR
"$tmp/venv/bin/python" -m pip --isolated --disable-pip-version-check --no-cache-dir install --no-index --require-hashes --find-links "$tmp/wheels" -r "$lock/requirements.txt"
"$tmp/venv/bin/python" -I "$here/check_fold.py" "$src"
