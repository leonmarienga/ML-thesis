#!/usr/bin/env bash
set -euo pipefail
for file in jul10_1445 jul11_0745 jul11_0945 jul11_1345; do
 jq -er 'select(.numberReturned==1)|.features[].properties|select(.monitoring_location_id=="USGS-04286000" and .parameter_code=="00065" and .approval_status=="Approved" and .qualifier==null and .unit_of_measure=="ft")|[.time,.value]|@tsv' "$file.json"
done
