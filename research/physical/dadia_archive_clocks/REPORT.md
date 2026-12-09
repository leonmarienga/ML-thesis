# Dadia 2022: a matching map area does not authenticate its vector acquisition time

**Disposition:** one authentic wildfire episode, separate from Caldor/NIROPS. Archived source/edition checks independently replayed; no new forecast evaluation, transfer result, or model promotion.

Source: [Copernicus EMS Rapid Mapping activation EMSR605](https://mapping.emergency.copernicus.eu/activations/EMSR605/), AOI01. The publisher currently links the four PDF/vector pairs pinned in [publisher-urls.txt](publisher-urls.txt). Two complete downloads of all eight objects matched SHA-256, and Python verified ZIP CRCs on the three delineation packages. Do not reuse these dates as original public receipt timestamps.

| Product | PDF post-event imagery, UTC | Catalog delivery (timezone not labeled) | Map / vector edition | Reported burnt area, ha | Vector post-event source-table join |
|---|---|---|---|---:|---|
| Initial delineation | 23 Jul 09:19; Pléiades, 0.5 m | 23 Jul 23:32:59 | v1 / v1 | 1,178.2 | ID 4, 23 Jul 09:19:11Z |
| Monitoring 1 | 24 Jul 08:44; SPOT7, 0.5 m | 25 Jul 10:14:11 | map v2 / VECTORS v1 | 1,959.9 | **ID 5 missing from source table** |
| Monitoring 2 | 26 Jul 08:29; SPOT7, 1.5 m | 26 Jul 17:14:11 | v1 / v1 | 3,859.2 | ID 5, 26 Jul 08:29:48Z |
| Grading | 27 Jul 08:20; SPOT6, 1.5 m | 27 Jul 17:44:02 | v1 / v1 | 4,421.9 | Different product; excluded from delineation joins |

All three delineation observed-event polygon area attributes agree with the separately published map totals to the displayed precision. That does **not** repair Monitoring 1: its polygon and post-event footprint both refer to source ID 5, but the provided DBF has no such source. The second monitoring product uses ID 5 for a *different* date, so joining across products would misdate the first monitoring polygon. Flags for explicitly unanalysed areas occur in the initial and second monitoring packages, but not in the first monitoring metadata; absent flags cannot certify equal coverage. All three pre-event source tables put the SPOT entry on 12 July **2021**, whereas the PDFs say 12 July **2022**; this discrepancy is unresolved. The initial map's event date is July 22 versus July 21 on the monitoring maps. Map activation is 12:00 UTC, whereas the catalog lists 10:15 without a displayed timezone. The initial catalog delivery date precedes the displayed map production date. None of these clocks establish original receipt of the archived files.

### Fixed-horizon consequence

The initial to Monitoring 1 PDF imagery gap is 23h25m, and Monitoring 1 to Monitoring 2 is 47h45m. With an illustrative ±1h tolerance, both are calendar-eligible for a separate 24h/48h retrospective score respectively, but neither qualifies for an source-linked vector pair: one side of each pair is missing an exact post-event source join. The initial and second monitoring vectors have individually linked post-event records yet are 71h10m apart at PDF precision. They cannot substitute into either fixed-horizon comparison. Even a valid imagery-to-imagery match is not a forecast issued when the imagery was acquired; coverage/class comparability and archived decision time must be checked separately. No geometry ranking or causal growth inference was calculated. A single activation is one episode, not three independent wildfire cases.

### Reproduce

Place exact published files and the index HTML in an input directory alongside the checked-in manifests; ensure the index digest or full content and edition links are reviewed if the live catalog changes. Run `python -I audit.py INPUT > audit.json` (Poppler pdftotext required) and `node check.mjs INPUT audit.json` (GDAL ogrinfo required). The latter independently read 17 DBF rows and the three shapefile attributes rather than using the former's stdlib DBF reader and GeoJSON, and checked imagery gaps. The PDF check used independent text-layout options of the same extractor. Both passed in two official fetch copies. Appending one byte to a PDF was refused. [audit.json](audit.json) preserves typed rows and both exact edition filenames. Source PDF/ZIP bytes are not republished in this checkpoint. No FEMA, FY2025, frozen Track A or participant data were accessed.
