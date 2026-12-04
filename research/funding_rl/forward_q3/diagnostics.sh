#!/usr/bin/env bash
set -euo pipefail
fields=disasterNumber,femaDeclarationString,state,fyDeclared,declarationType,declarationDate,incidentType,declarationTitle,incidentBeginDate,incidentEndDate
gis='https://services9.arcgis.com/GDVaV4SDJDDBT8gi/ArcGIS/rest/services/Disaster_Declarations_Summaries_v2/FeatureServer/0/query'
curl -fsS --max-time 28 -G "$gis" --data-urlencode "where=fyDeclared=2026 AND declarationType='DR' AND disasterNumber IN (4927,4930)" --data-urlencode "outFields=$fields" --data-urlencode "returnGeometry=false" --data-urlencode "returnDistinctValues=true" --data-urlencode "f=json" -o gis_two_exact.json
curl -fsS --max-time 28 'https://www.govinfo.gov/content/pkg/FR-2026-09-29/html/2026-19857.htm' -o notices.html
