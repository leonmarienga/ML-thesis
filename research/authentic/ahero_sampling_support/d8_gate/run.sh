#!/usr/bin/env bash
set -euo pipefail
dr=$(realpath "$1"); ac=$(realpath "$2")
cd "$(dirname "$0")"
sha256sum -c D8_PROTOCOL.sha256
printf '%s  %s\n' 8e66950c3fd2fab3ebfdac3ee67ac5542db058b2b622d88bb4c129e0140be4db "$dr" dece94bccc9c0acf8a551ae50b4fb0173df44b0578c7397b4716d1b0ece88375 "$ac" | sha256sum -c -
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
unzip -q "$dr" hyd_af_dir_15s.tif -d "$w"
unzip -q "$ac" hyd_af_acc_15s.tif -d "$w"
py=${PYTHON_GDAL:-/usr/bin/python3}
"$py" -B delineate.py "$w/hyd_af_dir_15s.tif" "$w/hyd_af_acc_15s.tif" "$w/result.json"
cmp RESULT.json "$w/result.json"
"$py" -B independent.py "$w/hyd_af_dir_15s.tif" "$w/hyd_af_acc_15s.tif" "$w/result.json" | cmp - INDEPENDENT.json
echo "Source data, native footprint and independent check match."
