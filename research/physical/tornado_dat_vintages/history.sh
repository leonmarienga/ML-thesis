#!/usr/bin/env bash
set -euo pipefail
base='https://services.dat.noaa.gov/arcgis/rest/services/nws_damageassessmenttoolkit/DamageViewer/FeatureServer/1/query'
fields='objectid,wfo,event_id,stormdate,starttime,endtime,startlat,startlon,endlat,endlon,length,width,efscale,efnum,created_date,last_edited_date,edit_time'
pids=()
for utc in current 2021-12-12 2021-12-17 2022-01-01 2022-03-01 2024-01-01; do
 params=()
 if [ "$utc" != current ]; then
  params+=(--data-urlencode "historicMoment=$(date -u -d "$utc 00:00:00" +%s)000")
 fi
 (
 curl -fsSG --max-time 26 "$base" --data-urlencode 'f=json' --data-urlencode 'where=objectid IN (1290283,1293083,1326700)' \
 --data-urlencode 'returnGeometry=false' --data-urlencode "outFields=$fields" --data-urlencode 'orderByFields=objectid ASC' \
 "${params[@]}" -o "history_$utc.json"
 ) &
 pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
