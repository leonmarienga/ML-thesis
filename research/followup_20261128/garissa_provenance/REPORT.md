# Garissa flood and road vector provenance audit

Downloaded and inspected all three actual source archives for [UNESCO IHP-WINS DOI 10.63253/cpuslc6m](https://doi.org/10.63253/cpuslc6m). The files confirm that the large affected-road extent is present in the data, not just in the catalogue display. The horizontal reference is WGS 84 longitude/latitude for all three source files; the unusual extent is not explained by treating one layer's units as projected metres.

| Resource | Observation anchor | Observed issue |
|---|---|---|
| May affected roads | May 5, 2024 by layer name | 64 records; FIDs 0–62 form a second cluster near 29.78–29.80°E, 9.32–9.34°N, outside the local water envelope. FIDs 4, 33 and 43 have zero coordinate length. Only FID 63 overlaps the local water envelope, as a multipart line with 547 components. |
| April potentially affected buildings | April 29, 2024 by filename and [April UNOSAT map](https://unosat.org/static/unosat_filesystem/3830/UNOSAT_A3_Natural_Landscape_FL20240426KEN_Garissa_1May2024_RevisedStat.pdf#page=1) | All 3,440 records contain the raw date bytes **02020429**, which GDAL displays as year 0202. Keep the original and record the expected date separately; do not join on that field unchecked. These are point features, not May observations or field-confirmed damaged structures. |
| May water extent | May 5, 2024 in its sensor field | One multipolygon (36,365 parts), failing the GDAL topology check on a ring self-intersection. The attribute reports 24.4534 km²; the [May UNOSAT map](https://unosat.org/static/unosat_filesystem/3835/UNOSAT_A3_Natural_Landscape_FL20240426KEN_Garisa_7May2024_RevisedStat.pdf#page=1) reports about 22 km². Neither value was validated or adopted as a recomputed area. Geometry validity, reference-water scope and publication/layer lineage must be resolved before a comparison. |

Selecting FID 63 by overlap of bounding rectangles is a **discovery filter**, not proof of water intersection, a corrected exposure estimate, or the original analysis boundary. The source records were not changed. Do not conclude a named origin for the distant cluster, or infer whether any physical road was open or closed from the flooded-water map.

## Sentinel-2 archive discovery

A narrow metadata query around the map's 07:26 UTC label yielded no items from the public Element 84 Earth Search Sentinel-2 L2A index. Repeating the same small WGS 84 box across the full UTC day returned one item, **S2A_37MEV_20240429_0_L2A**. Its SAFE product name and datatake identifier embed **07:26:21 UTC**. The catalogue tile sensing time is **07:50:08.531 UTC**. This explains how an exact tile-time search can miss a plausible candidate. It does not authenticate the exact granule used by UNOSAT. Digital Earth Africa's candidate STAC request returned HTTP 403 in this runtime; no availability inference. The candidate tile's 36.45% catalogued cloud cover is not a local valid-area fraction. No imagery pixels, SCL mask, or original analysis support were opened.

## Reproduction and limits

Run the public download commands in [fetch_sources.sh](fetch_sources.sh) in a clean copy beside [audit_garissa.py](audit_garissa.py); then compare /usr/bin/python3 -B audit_garissa.py with [audit.json](audit.json). GDAL 3.10.3 was used. The audit pins all five retrieved payloads by SHA-256. If a live source changes, preserve the distinction and do not silently substitute it. An independent direct SHP binary read confirmed all 64 road feature bounding boxes; a direct DBF read confirmed the malformed date. The original vectors are not redistributed in this checkpoint.

Do not interpret the approximately 26 km² from the April Sentinel-2 map versus approximately 22 km² from the May Pléiades map as a measured decline: sensor, processing, common valid support and source version remain unresolved. No authentic damage, road length, passability, aid needs, funding, model skill or FY2025 outcomes were estimated or accessed.
