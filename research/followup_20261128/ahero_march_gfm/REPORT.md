# March Ahero: Sentinel-1 flood classification near, not at, the bridge

**Result.** The original [EODC catalog record](https://stac.eodc.eu/api/v1/collections/GFM/items/ENSEMBLE_FLOOD_20260321T155635_VV_AF020M_E069N048T3) and its three aligned Copernicus Global Flood Monitoring native rasters were retrieved. The Ahero road-bridge river sampling point indexed in the [NEMA-hosted irrigation assessment, PDF page 52](https://nema.go.ke/wp-content/uploads/2026/02/ENVIS-00212-EIA-2409_AHERO-REHABILITATION.pdf#page=52) (34.920925° E, 0.172314° S) returns **0/1/0** in the flood, exclusion and reference masks. It is **excluded**, not a valid observation of no flooding. This GPS point is a water-quality sample at the road bridge, not a surveyed road-deck footprint. The [tagged Nyando Flood AI point](https://github.com/jameskoero/nyando-flood-ai/blob/v2.0.0/data/derived/gfm_layer_flags.csv#L2103), 1,130.43 m away, independently reads **1/0/0** in the provider rasters, reproducing the secondary report's location and classification. This uses the same source scene, not an independent flood measurement.

A native-grid examination centered on the NEMA coordinate uses spherical distances to pixel centers. Disjoint reporting classes use no-data first (any 255), then exclusion, reference water, then observed flood/no-detection. The [provider manual, PDF page 12](https://extwiki.eodc.eu/gfm_assets/gfm4.0_pum_2025.pdf#page=12) documents that an excluded or reference-water pixel can be written as zero in the flood layer. The three input layers must be read together.

| Radius to pixel center | All centers | Excluded | Observed, no detection | Flood-classified |
| ---: | ---: | ---: | ---: | ---: |
| 50 m | 19 | 17 | 2 | 0 |
| 100 m | 79 | 59 | 20 | 0 |
| 250 m | 493 | 365 | 128 | 0 |
| 500 m | 1,980 | 1,198 | 782 | 0 |
| 1,250 m | 12,389 | 5,377 | 6,604 | 408 |

No reference-water or no-data pixels occur inside those fixed circles under this coding. The nearest valid flood-classified pixel center within 1,250 m is 558.43 m from the GPS point. The circles are nested and do not constitute independent evidence; the reported distance is to a pixel center, not to a flood boundary. Observed pixels with no detection are not guaranteed dry. No road geometry or passability, flood depth, discharge, flood onset or inundation at the bridge is inferred.

## Keep the clocks apart

The EODC item records Sentinel-1A acquisition at 15:56:35 UTC (18:56:35 EAT), processing at 19:50:00.072036 UTC and item creation at 19:50:59.379955 UTC on 21 March 2026. [HTTP object receipts](CLOCKS.tsv) are consistent with archive processing, not proof of first public access or original agency receipt. Acquisition was 71 hours 12 minutes 35 seconds after the [preserved KMD alert](https://github.com/leonmarienga/ML-thesis/blob/0c1a022/research/followup_20261128/ahero_warning_clock/REPORT.md), not a measured warning lead to local onset. The secondary project selected the scene retrospectively. Neither the acquisition time nor the archived processing time alone admits the scene as a contemporaneous road decision input.

## Reproduce

- Exact STAC JSON is stored in `item.json`. The three authoritative asset URLs are pinned in `assets.tsv` and original-object SHA-256 in `FULL_SHA256SUMS`. The repository holds unresampled 135 × 135 native clips, not full tiles. Raw extraction uses `/usr/bin/python3 -B replay.py extract` with GDAL 3.10.3 and all three full assets named as listed, then checks every clip byte value against its raster source window.
- Independently run `/usr/bin/python3 -B replay.py replay | cmp RESULT.json -` with exact catalog and clips, and see `verification.txt` for the full-raster coordinate checks using `gdallocationinfo`. The isolated clip replay passed, and an altered mask was rejected at its digest. The adjacent 2024 Nyando observations, regional stage and overflow reporting from different sources are not fused here. No outcome data or model fitting was used.
