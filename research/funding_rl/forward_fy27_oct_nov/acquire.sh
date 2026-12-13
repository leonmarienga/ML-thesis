#!/usr/bin/env bash
set -euo pipefail
fields=disasterNumber,femaDeclarationString,state,fyDeclared,declarationType,declarationDate,incidentType,declarationTitle,incidentBeginDate,incidentEndDate
curl -fsS --max-time 28 -G "https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries" --data-urlencode "\$filter=fyDeclared eq 2027 and declarationType eq 'DR' and declarationDate ge 2026-10-01T00:00:00Z and declarationDate lt 2026-12-01T00:00:00Z" --data-urlencode "\$select=$fields" --data-urlencode "\$top=1000" --data-urlencode "\$inlinecount=allpages" -D OPENFEMA_HEADERS.txt -o openfema.json & f=$!
curl -fsS --max-time 28 -G "https://services9.arcgis.com/GDVaV4SDJDDBT8gi/ArcGIS/rest/services/Disaster_Declarations_Summaries_v2/FeatureServer/0/query" --data-urlencode "where=fyDeclared=2027 AND declarationType='DR' AND declarationDate>=TIMESTAMP '2026-10-01 00:00:00' AND declarationDate<TIMESTAMP '2026-12-01 00:00:00'" --data-urlencode "outFields=$fields" --data-urlencode "returnGeometry=false" --data-urlencode "returnDistinctValues=true" --data-urlencode "f=json" -D GIS_HEADERS.txt -o gis.json & g=$!
wait "$f"
wait "$g"
