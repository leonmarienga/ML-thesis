#!/usr/bin/env bash
set -euo pipefail
a="$1"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
echo "0c882c315b64d5236b3569f891e9ad71421bc5b7d92a5710ceb1ae3b7f34c6cf  $a" | sha256sum -c
tar -xzf "$a" --no-same-owner --no-same-permissions -C "$dir"
d="$dir/Stormwater-Management-Model-7952ca837988b1c32f791812eccc9fd64547e093"
gcc -std=gnu17 -O2 -fopenmp -I "$d/src/solver/include" "$d/src/run/main.c" "$d"/src/solver/*.c -lm -o "$2"
"$2" --version
