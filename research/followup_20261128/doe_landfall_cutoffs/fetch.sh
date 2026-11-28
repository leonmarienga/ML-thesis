#!/usr/bin/env bash
# Public NHC physical anchor sources only. No DOE bulletin or disaster labels.
set -euo pipefail
root=https://prod-west-nhc.woc.noaa.gov
dest=${1:?provide a fresh output directory}
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
mkdir "$dest"
for y in {2019..2024}; do
 curl -fsS --retry 1 --max-time 25 --max-filesize 2000000 "$root/data/tcr/index.php?basin=atl&season=$y" -o "$dest/$y.html"
done
while read -r path; do
 [[ "$path" =~ ^/data/tcr/AL[0-9]{6}_[A-Za-z]+\.pdf$ ]] || exit 1
 file="${path##*/}"
 # Independent named link provenance is verified again by build_cutoffs.py.
 curl -fsS --retry 1 --max-time 60 --max-filesize 42000000 "$root$path" -o "$dest/$file"
done < "$here/source-paths.txt"
