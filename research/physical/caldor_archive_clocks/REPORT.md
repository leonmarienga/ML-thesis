# Caldor wildfire: archive names backdate incident bulletins

**RQ2 authentic wildfire evidence audit | 2026-12-09.** This purposive sample checks six surviving joint incident-command PDFs already indexed by their publisher's InciWeb archive. It does not estimate wildfire propagation or document the completeness of the archive. Incident identity (Caldor, InciWeb 7801; August 14, 2021 start) was checked on the PDF covers/content and the [CAL FIRE incident record](https://www.fire.ca.gov/incidents/2021/8/14/caldor-fire). The PDF covers and reported numbers were transcribed, not original public transmission logs; raw bytes are not bundled.

## What the date fields say

[records.json](records.json) lists the exact publisher object keys for [Aug 21](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210721-085720-0.pdf#page=1), [Aug 28](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210728-091519-0.pdf#page=1), [Sep 15](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210815-101645-0.pdf#page=1), [Sep 26](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210826-102636-0.pdf#page=1), [Sep 28](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210828-100745-0.pdf#page=1) and [Sep 30](https://inci-web-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2022-10/pict20210830-114114-0.pdf#page=1). In all six, the date printed inside the bulletin is **31 days later** than the date-looking token in the object name. The mismatch is consistent with a one-month offset in these examples, but the filename-generation mechanism was not verified. The storage directory's 2022-10 is another archive label. Cover time and timezone were recorded where stated, not guessed where absent. No original delivery receipt or first-release record was recovered.

The following five comparisons use illustrative calendar day ends, not real dispatch or observation times. The cover date is a documentary timestamp and is not credited as a verified availability clock.

| Cutoff in 2021 | IDs eligible using filename | IDs eligible using cover | Filename-only premature IDs | Verified original recipient |
|---|---:|---:|---:|---:|
| Aug 20 | 3 | 0 | 3 | 0 |
| Aug 27 | 4 | 1 | 3 | 0 |
| Aug 31 | 6 | 2 | 4 | 0 |
| Sep 27 | 6 | 4 | 2 | 0 |
| Sep 30 | 6 | 6 | 0 | 0 |

For Aug 31, choosing the latest by name would swap in the Sep 30 bulletin's **221,775 acres** instead of the Aug 28 bulletin's **149,684 acres**, a 72,091-acre difference in the selected reports, not a measured growth error. The Sep 26 and Sep 28 reports repeat 221,774 acres; that does not independently establish zero fire spread. A bulletin number does not identify its mapping interval, and an acreage estimate does not identify where the perimeter changed.

## Quantity and source distinctions

The [WFIGS final-perimeter feature](https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/WFIGS_Interagency_Perimeters/FeatureServer/0/58464) for Caldor has incident-size 221,835, matching CAL FIRE's displayed final acreage. Its stored GIS acres are 221,783.9 and system-calculated geodesic acres are 221,785.545839378, both distinct fields; see the [WFIGS publisher metadata](https://www.arcgis.com/sharing/rest/content/items/d1c32af3212341869b3c810f1a215824/info/metadata/metadata.xml?format=default&output=html). On this final-perimeter feature the polygon timestamp displays a 2026 date and creation/last-edit fields are blank. Neither that field nor the 2021 discovery time establishes the existence of these geometry bytes in the historical decision window. The displayed containment dates also differ (Oct 11 in WFIGS and Oct 21 on CAL FIRE); preserve both until the source record history explains their relationship.

The [FireBench Caldor documentation](https://firebench.readthedocs.io/en/develop/benchmarks/California/01_Caldor.html#infrared-fire-perimeters) points to a redistributed group of 21 aircraft infrared perimeters. It describes image acquisition date/time and manual geometry processing, not original public receipt. The underlying bundle and original acquisition reports were not independently checked here and are a separate retrospective-validation lead. To score spread, first verify exact package version, acquisition intervals and perimeter lineage, then compare change with a persistence baseline without using final burn extent as an earlier input.

## Replay and admission

`python -B replay.py | cmp - output.json` and `node verify.cjs`. Both reproduced the documentary eligibility and scalar comparisons. The sample provides a concrete filename-leakage counterexample, not a general leakage rate. No authentic as-of feature, measured geometry outcome, funding record or FY2025 label was admitted.
