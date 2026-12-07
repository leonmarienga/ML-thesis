#!/usr/bin/env bash
set -euo pipefail
basins=$(realpath "$1")
pour=$(realpath "$2")
cd "$(dirname "$0")"
sha256sum -c VECTOR_PROTOCOL.sha256
printf '%s  %s\n' '257f583e943cd3d7f64c40154db86465ebb6952bc9e2afa4ac17ffd019eb6453' "$basins" '73d1b2befac117b9cec00363249d52036c35e582e4e35a6dd16461745f472639' "$pour" | sha256sum -c -
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
unzip -oq "$basins" 'hybas_af_lev12_v1c.*' -d "$scratch"
unzip -oq "$pour" 'hybas_pour_lev12_v1.*' -d "$scratch"
s="$scratch/hybas_af_lev12_v1c.shp"
ogr2ogr -f CSV /vsistdout/ "$s" > "$scratch/all.csv"
ogr2ogr -f GeoJSON -spat 34.88 -0.20 35.06 -0.10 "$scratch/region.geojson" "$s"
python -I -S -B audit.py "$scratch/all.csv" "$scratch/region.geojson" "$scratch/RESULT.json"
test "$(sha256sum "$scratch/RESULT.json" | cut -d' ' -f1)" = "$(cut -d' ' -f1 RESULT_SHA256.txt)"
python -I -S -B independent.py "$scratch/hybas_af_lev12_v1c.dbf" "$scratch/region.geojson" "$scratch/RESULT.json" | cmp - INDEPENDENT.json
ogr2ogr -f GeoJSON -where 'HYBAS_ID IN (1121149050,1121150160)' "$scratch/pour.geojson" "$scratch/hybas_pour_lev12_v1.shp"
python -I -S -B pour.py "$scratch/RESULT.json" "$scratch/pour.geojson" | cmp - POUR.json
echo 'Exact geometry audit results and independent checks matched.'
