# Ahero warning week: six catalog hits, one locally usable scene slice

**RQ2/RQ4 retrospective coverage audit.** The earlier [single-scene native radar check](https://github.com/leonmarienga/ML-thesis/blob/a8378baaefc5cd9bc3ccfaa64ad6a05e63c7fac3/research/followup_20261128/ahero_march_gfm/REPORT.md) used a scene pointed out after the flood. This follow-up stopped selecting by flood detections and enumerated every record returned by a fixed [provider STAC search](https://stac.eodc.eu/api/v1/search) for the seven UTC days beginning at 2026-03-18 00:00 and the Ahero box [34.909, −0.184, 34.933, −0.160] in WGS84. A small bridge-only box returned the same six IDs. Both current responses declare six matches and have no next page. The result is a catalog-version census, not proof the archive is complete or corrected around the incident. Exact source bytes of the two responses are retained compressed.

All six items publish the same tile bounding box, but their actual measured swaths are narrower. They belong to three satellite/absolute-orbit groups: March 19 S1A orbit 063698, March 21 S1A orbit 063727 (two 25-second adjoining products), and March 22 S1C orbit 006871 (three 25-second adjoining products). The unit is an archived slice, not an independent flood or response episode. We preserved all slice timestamps despite identical advertised tile footprints.

| Date and catalog slices (UTC) | Locally valid flood or no-detection pixels within 1,250 m | State at the NEMA Ahero road-bridge river sample |
|---|---|---|
| Mar 19 16:12:29 | 0; all 12,389 are no-data | No data |
| Mar 21 15:56:10 | 0; all 12,389 are no-data | No data |
| Mar 21 15:56:35 | 7,012 valid (408 flood, 6,604 no detection); 5,377 excluded | Excluded |
| Mar 22 03:27:05, 03:27:30, 03:27:55 | 0 in each; all 12,389 are no-data in each | No data in each |

There are zero valid classifications **at the road-bridge sampling coordinate** across the entire returned set. A positive nearby witness is reproduced in only the earlier scene. No-data in earlier or later slices must not be treated as a dry observation, establishing flood onset, persistence, recession or road accessibility. The single valid contemporaneous flood observation for nearby pixels still does not establish agency receipt at the time. Inner-circle counts, raw codes, acquisition, processing and recorded item creation times are preserved for all 24 slice/radius comparisons.

## Reproduce and verify

- `capture.sh` specifies both searches and the three exact provider URLs per scene from `ASSETS.tsv`. The full source digests are in `FULL_SHA256SUMS`; network retrieval is optional. A later answer from the catalog need not be identical or use the same edition.
- `CATALOG.json.gz` and `BRIDGE_QUERY.json.gz` decompress to exact recorded response bytes. `PIXELS.json.gz` stores the three aligned row-major native byte arrays for every scene at the same unresampled 135 × 135 source window (x=10985, y=2488). The base geotransform and GDAL CRS check are in the replay. Run `/usr/bin/python3 -B replay.py replay | cmp RESULTS.csv -`, with GDAL 3.10.3, to reproduce the 24 rows. The stage need not contain network credentials or the full assets. A corrupted array archive was refused.
- With the full assets, run `/usr/bin/python3 -B verify_points.py`. The separate GDAL CLI path checks both point indices and all 12 three-layer tuples, reads native 255 bytes when the location reporter suppresses no-data, and confirms that the two STAC queries return the same IDs. The selected March 21 scene's 100, 250, 500 and 1,250 m counts match the earlier native clip experiment.
- Operational observations, road access and archive receipt remain separate evidence types. No funding target, FY2025 outcome, historical model refit or forecast scoring was used.
