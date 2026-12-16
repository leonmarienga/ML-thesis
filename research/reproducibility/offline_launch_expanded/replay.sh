#!/usr/bin/env bash
set -euo pipefail
gate=$(cd "$(dirname "$0")" && pwd)
w=$(realpath "${1:?supply all exact wheels}")
src=$(realpath "${2:?supply the pinned source tree}")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
test "$(git hash-object "$src/analysis/thesis_forward_models.py")" = f9e4a4a4359853b10960f28a74e0af9e258e468d
test "$(git hash-object "$src/analysis/thesis_hazard_features.py")" = c9f8e7a3f81c7c5c6b8b92d569f346206c91e7b3
test "$(git hash-object "$src/research/requirements.txt")" = af6c62e8f42c36edffd3b763ce3f2b5bde031ed6
(cd "$w" && sha256sum -c "$gate/WHEELS.sha256")
mkdir "$tmp/wheels"
while read -r hash name; do ln -s "$w/$name" "$tmp/wheels/$name"; done < "$gate/WHEELS.sha256"
python3.12 -m venv "$tmp/venv"
py=$tmp/venv/bin/python
pip() { "$py" -m pip --isolated --disable-pip-version-check --no-cache-dir "$@"; }
pip install --no-index --require-hashes --find-links "$tmp/wheels" -r "$gate/requirements.txt"
pip check
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PROJ_NETWORK=OFF
export OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES=X86_V4,AVX512_ICL,AVX512_SPR
"$py" -I "$src/analysis/thesis_forward_models.py" --help >"$tmp/help" 2>&1 && exit 3 || true
# Isolated-mode CPython does not add the script directory to its import path.
grep -F 'No module named' "$tmp/help" | grep -F thesis_hazard_features
"$py" -E -s "$src/analysis/thesis_forward_models.py" --help >"$tmp/help"
grep -- '--workers' "$tmp/help"
"$py" -I - <<'PY'
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import geopandas as gpd
import openpyxl
import pyogrio
from pyproj import Geod
from shapely.geometry import Point
import threadpoolctl
assert threadpoolctl.__version__ == '3.8.0'
assert math.isclose(Geod(ellps='WGS84').inv(0,0,1,0)[2], 111319.49079327357, abs_tol=1e-6)
with TemporaryDirectory() as d:
    geo=Path(d)/'fictional.geojson'
    gpd.GeoDataFrame({'case':[1]},geometry=[Point(0,0)],crs='EPSG:4326').to_file(geo,driver='GeoJSON',engine='pyogrio')
    assert gpd.read_file(geo,engine='pyogrio').geometry.iloc[0].equals(Point(0,0))
    book=Path(d)/'fictional.xlsx'
    w=openpyxl.Workbook(); w.active['A1']=42; w.save(book)
    assert openpyxl.load_workbook(book,read_only=True).active['A1'].value==42
print('PASS: geometry, geodesic and workbook checks on fictional inputs')
PY
if pip install --dry-run --no-index --find-links "$tmp/wheels" -r "$src/research/requirements.txt" >"$tmp/full" 2>&1; then echo "unexpected full resolution success"; exit 1; fi
grep -F 'No matching distribution' "$tmp/full"
