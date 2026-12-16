#!/usr/bin/env bash
set -euo pipefail
gate=$(cd "$(dirname "$0")" && pwd)
wheels=$(realpath "${1:?supply the numeric wheel directory}")
src=$(realpath "${2:?supply the pinned checkout}")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
test "$(git hash-object "$src/analysis/thesis_forward_models.py")" = f9e4a4a4359853b10960f28a74e0af9e258e468d
test "$(git hash-object "$src/analysis/thesis_hazard_features.py")" = c9f8e7a3f81c7c5c6b8b92d569f346206c91e7b3
test "$(git hash-object "$src/research/requirements.txt")" = af6c62e8f42c36edffd3b763ce3f2b5bde031ed6
(cd "$wheels" && sha256sum -c "$gate/WHEELS.sha256")
mkdir "$tmp/numeric-wheels"
while read -r hash wheel; do ln -s "$wheels/$wheel" "$tmp/numeric-wheels/$wheel"; done < "$gate/WHEELS.sha256"
python3.12 -m venv "$tmp/venv"
py=$tmp/venv/bin/python
pip() { "$py" -m pip --isolated --disable-pip-version-check --no-cache-dir "$@"; }
pip install --no-index --require-hashes --find-links "$tmp/numeric-wheels" -r "$gate/numeric-requirements.txt"
pip check
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES=X86_V4,AVX512_ICL,AVX512_SPR "$py" -I - <<'PY'
import json
import numpy as np
import threadpoolctl
from sklearn.ensemble import ExtraTreesRegressor
x = np.arange(8).reshape(-1, 1)
y = [1, 2, 2, 4, 7, 11, 16, 22]
assert np.array_equal(ExtraTreesRegressor(n_estimators=7, random_state=401, n_jobs=1).fit(x, y).predict(x), y)
print(json.dumps({"synthetic_fit_exact": len(x), "blas": [(v["architecture"], v["num_threads"]) for v in threadpoolctl.threadpool_info() if v["user_api"] == "blas"]}))
PY
if "$py" "$src/analysis/thesis_forward_models.py" --help >"$tmp/launch" 2>&1; then echo "unexpected launch success"; exit 1; fi
grep -F "No module named 'geopandas'" "$tmp/launch"
if pip install --dry-run --no-index --find-links "$tmp/numeric-wheels" -r "$src/research/requirements.txt" >"$tmp/full" 2>&1; then echo "unexpected full resolution success"; exit 1; fi
grep -F 'No matching distribution found for openpyxl==3.1.5' "$tmp/full"
