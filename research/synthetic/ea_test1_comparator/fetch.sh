#!/usr/bin/env bash
# Fetch only the named external comparator archives and immutable public fixtures.
set -euo pipefail
out="${1:?new evidence directory required}"
mkdir "$out"
cd "$out"
ref=8b448b40781eae5dd91bed35b73fec3d81f6fb2c
raw=https://raw.githubusercontent.com/scott-jeffers/benchmark1d2d/$ref
site=https://scott-jeffers.github.io/benchmark1d2d
repo=https://github.com/scott-jeffers/benchmark1d2d
get() { curl -fsSL --max-time 25 --max-filesize 1000000 "$1" -o "$2"; }
get "$site/data/inputs/A2C-EA1/lisflood-fv1.zip" model.zip
get "$repo/releases/download/run-files/A2C-EA1.lisflood-fv1.outputs.zip" fv1.zip
get "$raw/site/fixtures/curves/A2C-EA1/lisflood-fv1.json" curve.json
get "$raw/test_catalog/track_a/2d_intercomparison/A2C-EA1_disconnected_water_body/manifest.json" manifest.json
