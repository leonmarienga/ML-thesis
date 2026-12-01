#!/usr/bin/env bash
# Download only public, named source receipts. Run from the audit directory.
set -euo pipefail
base=https://ihp-wins.unesco.org/dataset/129890a8-5bd6-45bf-b890-135c5eaf9278/resource
fetch(){ test ! -e "$1"; curl -fLsS --max-time 60 --max-filesize 22000000 "$2" -o "$1"; }
fetch road.zip "$base/9d132a37-1d0f-4e86-9c62-83651afd7d0d/download/pl_20240505_affectedroad_garissa.zip"
fetch water.zip "$base/9d7107bc-e1bc-4b70-8940-f923835b086b/download/pl_20240505_waterextent_garissa.zip"
fetch buildings.zip "$base/3129297e-4183-4b61-b564-561c1a0abae6/download/s2_20240429_potentiallyaffectedstructure_garissa.zip"
stac='https://earth-search.aws.element84.com/v1/search?collections=sentinel-2-l2a&bbox=39.59225,-0.519,39.68446,-0.41455&datetime='
fetch earthsearch.json "${stac}2024-04-29T07%3A15%3A00Z%2F2024-04-29T07%3A40%3A00Z&limit=15"
fetch earthsearch-day.json "${stac}2024-04-29T00%3A00%3A00Z%2F2024-04-29T23%3A59%3A59Z&limit=15"
