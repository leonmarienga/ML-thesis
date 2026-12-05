#!/usr/bin/env bash
set -euo pipefail
base='https://services.dat.noaa.gov/arcgis/rest/services/nws_damageassessmenttoolkit/DamageViewer/FeatureServer/1'
where="stormdate >= TIMESTAMP '2021-12-10 12:00:00' AND stormdate < TIMESTAMP '2021-12-12 00:00:00' AND wfo IN ('PAH','LMK','MEG')"
params=(--data-urlencode 'f=json' --data-urlencode "where=$where")
curl -fsSG --max-time 30 "$base/query" "${params[@]}" --data-urlencode 'returnCountOnly=true' -o line_count.json &
curl -fsSG --max-time 30 "$base/query" "${params[@]}" --data-urlencode 'returnGeometry=false' --data-urlencode 'outFields=objectid,wfo,event_id,stormdate,starttime,endtime,startlat,startlon,endlat,endlon,length,width,efscale,efnum,created_date,last_edited_date,edit_time' --data-urlencode 'orderByFields=objectid ASC' -o lines.json &
wait
revision="(event_id LIKE '%Mayfield%' OR (length >= 100 AND startlat >= 35 AND startlat <= 38 AND startlon >= -90.5 AND startlon <= -87.0)) AND ((starttime >= TIMESTAMP '2021-12-10 12:00:00' AND starttime < TIMESTAMP '2021-12-12 00:00:00') OR (stormdate >= TIMESTAMP '2021-12-10 12:00:00' AND stormdate < TIMESTAMP '2021-12-12 00:00:00'))"
curl -fsSG --max-time 30 "$base/query" --data-urlencode 'f=json' --data-urlencode "where=$revision" --data-urlencode 'returnGeometry=false' --data-urlencode 'outFields=objectid,wfo,event_id,stormdate,starttime,endtime,startlat,startlon,endlat,endlon,length,width,efscale,efnum,created_date,last_edited_date,edit_time' --data-urlencode 'orderByFields=objectid ASC' -o lines_sensitivity.json
any=''
for office in PAH LMK MEG; do
  predicate="wfo='$office' OR wfo LIKE '$office,%' OR wfo LIKE '%,$office,%' OR wfo LIKE '%,$office'"
  any="${any:+$any OR }$predicate"
done
date_only="stormdate >= TIMESTAMP '2021-12-10 12:00:00' AND stormdate < TIMESTAMP '2021-12-12 00:00:00'"
params=(--data-urlencode 'f=json' --data-urlencode "where=$date_only AND ($any)")
curl -fsSG --max-time 30 "$base/query" "${params[@]}" --data-urlencode 'returnCountOnly=true' -o tokens_count.json
curl -fsSG --max-time 30 "$base/query" "${params[@]}" --data-urlencode 'returnGeometry=false' --data-urlencode 'outFields=objectid,wfo,event_id,stormdate,starttime,endtime,startlat,startlon,endlat,endlon,length,width,efscale,efnum,created_date,last_edited_date,edit_time' --data-urlencode 'orderByFields=objectid ASC' -o tokens.json
