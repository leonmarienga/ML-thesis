#!/usr/bin/env bash
set -euo pipefail
a="$1"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
echo "2671c29306c6e59d94296a0a3f2173dc4e396a3a08ade18ae35dbe111b9af8b8  $a" | sha256sum -c
tar -xzf "$a" --no-same-owner --no-same-permissions -C "$dir"
d="$dir/Stormwater-Management-Model-5.2.4"
gcc -std=gnu17 -O2 -fopenmp -I "$d/src/solver/include" "$d/src/run/main.c" "$d"/src/solver/*.c -lm -o "$2"
"$2" --version
