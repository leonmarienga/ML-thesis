#!/usr/bin/env bash
# Fetch the exact two forecast ranges and controlled observation archives only.
set -euo pipefail
out="${1:?Usage: bash fetch.sh NEW_OUTPUT_DIRECTORY}"
mkdir "$out"
cd "$out"
h="https://noaa-hrrr-bdp-pds.s3.amazonaws.com/hrrr.20240925/conus/"
while read -r hour start end total etag; do
  url="${h}hrrr.t12z.wrfsfcf${hour}.grib2"
  curl -fsS --max-time 30 --max-filesize "$((end-start+1))" \
    --range "$start-$end" -H "If-Match: \"$etag\"" -D "f${hour}.response" "$url" -o "f${hour}.grb2"
  tr -d '\r' < "f${hour}.response" | grep -Fxi "content-range: bytes $start-$end/$total"
done <<'RANGES'
24 64903066 66045648 158571911 7fba667835acca18b83ffbc0d7d6d862
48 63936402 65312004 153190174 087703733a07c935476e87ca3a6fd54a
RANGES
for day in 26 27; do
  key="ncep_stage_iv_source_files_202409${day}"
  curl -fsS --max-time 30 --max-filesize 1000000 \
    "https://water.noaa.gov/resources/downloads/precip/stageIV/2024/09/${day}/$key.tar" -o "stage${day}.tar"
  tar -xOf "stage${day}.tar" "$key/conus_202409${day}_24h.grb2" > "stage${day}.grb2"
done
sha256sum -c <<'HASHES'
c183407a310bc40fbe656f18e5f73c3828d7cb909ceeb8f63c56ccf1ee3cce41  stage26.tar
f571fedf4b3598337cf52a5206e30773807be178b1947ab300799072a8460de9  stage27.tar
HASHES
