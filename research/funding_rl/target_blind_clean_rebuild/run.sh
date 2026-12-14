#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")"; pwd)
wheels=$(realpath "${1:?path to exact wheel cache}")
input=$(realpath "${2:?path to historical pinned cohort CSV}")
job=${3:?new work directory, outside this source directory}
mkdir "$job"
job=$(cd "$job"; pwd)
(cd "$wheels"; sha256sum -c "$here/WHEELS.sha256")
python -m venv --without-pip "$job/env"
mapfile -t names < <(awk '{print $2}' "$here/WHEELS.sha256")
args=()
for name in "${names[@]}"; do args+=("$wheels/$name"); done
PIP_CONFIG_FILE=/dev/null PIP_NO_INDEX=1 PYTHONNOUSERSITE=1 python -m pip --python "$job/env/bin/python" install --no-index --no-deps --no-cache-dir "${args[@]}"
PIP_CONFIG_FILE=/dev/null PIP_NO_INDEX=1 python -m pip --python "$job/env/bin/python" check
mkdir "$job/home"
(cd "$job"; env -i PATH=/usr/bin:/bin HOME="$job/home" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 "$job/env/bin/python" -I -B "$here/run_clean.py" "$input" "$job/results")
