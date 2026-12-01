# Carlisle Desmond 2015: verified surveyed flood outline

**New measured-severity evidence in an existing event.** This is a surveyed-source agency outline, not a synthetic flood, public receipt record or independent storm. It supports one retrospective extent layer, not a depth grid, time-varying inundation or actual relief outcome.

The [Environment Agency Recorded Flood Outlines catalogue](https://environment.data.gov.uk/dataset/8c75e700-d465-11e4-8b5b-f0def148f590) and [source field guide](https://environment.data.gov.uk/file-management-open/data-sets/ed73f2e8-a3c2-44db-952d-6e359c7c3987/files/Guidance_Recorded_Flood_Outline_v6_2.pdf) distinguish georeferenced polygons, boundary source, quality and event metadata. The [bounded discovery query](https://environment.data.gov.uk/geoservices/datasets/8c75e700-d465-11e4-8b5b-f0def148f590/ogc/features/v1/collections/Recorded_Flood_Outlines/items?bbox=-2.99%2C54.86%2C-2.87%2C54.93&limit=100&f=json) returned 33 features. Selecting by the full documented event name and date found one row. A [separate exact-ID query](https://environment.data.gov.uk/geoservices/datasets/8c75e700-d465-11e4-8b5b-f0def148f590/ogc/features/v1/collections/Recorded_Flood_Outlines/items/Recorded_Flood_Outlines.26355?f=json) returned a single feature with identical geometry and properties, not a second survey. The exact single-geometry response is retained; unrelated discovery rows are not redistributed.

| Field | Verified fact |
| --- | --- |
| Source feature / outline / event group | Recorded_Flood_Outlines.26355 / 4078182 / 4175 |
| Event name | Carlisle (including Crosby-on-Eden) 05_12_2015 |
| Provider-labelled dates | 5–7 December 2015; no cell timing or observed persistence |
| Boundary source / data provider / quality | Survey / Environment Agency / Good |
| Hazard metadata | Main river, overtopping of defences; accepted into the flood map and historic flood map |
| Geometry | Valid MultiPolygon in delivered EPSG:4326 and reprojected EPSG:27700; 17 polygon components, 25 interior rings |
| Area | About **14.20 km²** for the entire archived feature, including geometry outside an arbitrary discovery box where applicable. No AOI clipping, infill or hole repair |
| Source/version | Exact ID response at server snapshot 2026-12-01T20:19:13.145Z, 53,114 bytes, hash in the receipt; not a 2015 first release |

Area uses GDAL/PROJ with GIS longitude/latitude order then British National Grid. Summing polygon shells less holes by a separate translated-coordinate decimal shoelace routine agrees with the OGR area to approximately 0.000001 m² on this host; this checks arithmetic **not measurement accuracy**. The printed decimal precision in the receipt is for replay, not a claim of geographic precision. The underlying surveyed point files and precise survey timestamps were not retrieved.

The [National Flood Resilience Review, Fig. 2, PDF page 60](https://assets.publishing.service.gov.uk/media/5a7f973de5274a2e8ab4d1af/national-flood-resilience-review.pdf#page=60) explicitly shows an observed December 2015 outline separately from the Extreme Flood Outline; Fig. 3 separately compares the observed outline to a modeled stress case. These are matching event labels and distinct categories, not a geometric match to the current agency feature. The report figure was inspected, not georeferenced or scored. Do not use the stress-test footprint, the 2005 Carlisle survey or a gallery image as additional 2015 measured truth.

## Thesis use and replay

The [hourly Sheepmount intake](https://github.com/leonmarienga/ML-thesis/blob/bddffe63ea8f88f1dafa83cbf24d04141c1dbb59/research/followup_20261128/camels_gb_desmond/REPORT.md), [online warning ledger](https://github.com/leonmarienga/ML-thesis/blob/4823cd1264f2387d1d664bcacfaa58090c75ccf6/research/followup_20261128/desmond_warning_clock/REPORT.md) and surveyed outline supply different endpoints for **one** storm: precipitation/discharge support, area-specific issued warnings/contact counts, and an event-area footprint. The outline does not tell us which cells were dry outside it, water depth, how long each location was flooded, property interior damage, route passability, individual receipt or need. The source guide specifically warns not all past floods are represented and some records may be approximate points represented as circles. The selected feature is survey-tagged and geometrically valid; this does not independently attest completeness. Pinned simulated LISFLOOD-FP outputs would be model comparators, not additional surveyed observations. No such model outputs, FY2025 declarations or fiscal outcomes were used.

Run `/usr/bin/python3 -I audit.py | cmp - receipt.json` with GDAL 3.10.3 Python bindings. A clean directory containing only the script and saved exact-ID artifact matched. The optional 33-feature local acquisition confirms the same bytes at the feature object level; its exact SHA-256 is in the summary, but the aggregate response is not required. The downloaded National Flood Resilience Review is referenced and hash-pinned, not redistributed.

**Licence and attribution for the included agency feature:** Open Government Licence. © Environment Agency copyright and/or database right 2025. All rights reserved.
