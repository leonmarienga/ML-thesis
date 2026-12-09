#!/usr/bin/env bash
set -euo pipefail
p=${PYTHON_NOTEBOOK:-nb-env/bin/python}
P="$(realpath "$(dirname "$p")")/$(basename "$p")"
root=$(realpath "$1")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out"/{config,ipython,runtime}
env -i PATH="/usr/bin:/bin" HOME="$out" JUPYTER_CONFIG_DIR="$out/config" \
  JUPYTER_RUNTIME_DIR="$out/runtime" IPYTHONDIR="$out/ipython" \
  timeout 30 "$P" -Xfrozen_modules=off -I -B execute.py "$root" T28.ipynb "$out/T28.executed.ipynb" > "$out/TRANSCRIPT.txt"
