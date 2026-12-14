# Washita ’92: two-source daily discharge crosswalk

Compared the fixed USDA published table with the USGS Water Data daily collection for the exact same printed dates, 1992-05-16 through 1992-06-30. Station pairs were fixed before joining values. Source records are not independent measurements: the USDA campaign report attributes its discharge table to USGS gaging. This is a check of source identity, revisions or transcription discrepancies, not a new hydrological validation sample.

## Sources and scope

- USDA Agricultural Research Service [campaign report, Table III-2](https://www.ars.usda.gov/ARSUserFiles/80420510/SoilMoistureProgram/chap3.pdf) transcribed at [the preceding checkpoint](https://github.com/leonmarienga/ML-thesis/blob/2a220d847c53fca083e137573eae7beb24df5619/research/physical/washita92_daily/daily.csv). Source attribution and station numbering remain intact.
- USGS Water Data [07327447](https://api.waterdata.usgs.gov/ogcapi/v0/collections/daily/items?monitoring_location_id=USGS-07327447&parameter_code=00060&statistic_id=00003&time=1992-05-16%2F1992-06-30&limit=100) and [07327550](https://api.waterdata.usgs.gov/ogcapi/v0/collections/daily/items?monitoring_location_id=USGS-07327550&parameter_code=00060&statistic_id=00003&time=1992-05-16%2F1992-06-30&limit=100). The saved CSV projects ISO date and displayed value from both public API HTML tables, after ordering by date. Each rendered table had 46 records for the requested ID, parameter 00060 and statistic 00003, unit ft³/s, Approved, no qualifier displayed. Series identifiers: 07327447 `8e2915597c594e8b86d875f593ef3707`, 07327550 `2dcd5433451f4c988079912d8d0cb02a`. The two series displayed uniform last-modified metadata 2025-03-11 16:18:00.982330 UTC and 16:11:48.472184 UTC respectively. These are current catalog metadata, not observation or first-publication clocks.

## Results

| Pair | Exact on shared date labels | Source differences (USDA → USGS, cfs) | USGS only |
|---|---:|---|---|
| ARS 526 / USGS 07327447 | 46/46 | None | None |
| ARS 521 / USGS 07327550 | 43/45 | June 27: 84 → 67; June 28: 454 → 427 | May 16: 48 (empty in USDA table) |

The official [USDA flow catalog](https://catalog.data.gov/dataset/little-washita-river-experimental-watershed-oklahoma-flow) supplies the Cement site linkage; the East of Ninnekah name and agreement provide a strong archival daily crosswalk for this interval, not proof of complete station/epoch or rating equivalence. The two differences are concentrated next to a runoff rise, but their cause was not identified. Preserve both sources and never backfill the USDA blank invisibly. For comparisons explicitly targeting the *current approved daily archive*, use USGS consistently and retain a legacy-source sensitivity. On the same 44 pairs, persistence MAE stays 44.41 cfs at Cement and changes from 96.00 to 96.77 cfs at East of Ninnekah. Daily maximum dates and magnitudes are unchanged in this window. No basin delineation, subdaily peaks, first-publication times, forecasting skill or independent storm replication were established.

## Reproduce

From this directory, run `python3 -I compare.py | cmp summary.json -`. The comparison requires the unchanged sibling USDA CSV, asserted by SHA-256. It matches exact date labels and aggregates without imputing the missing datum. Keep the case in development; investigate unit-value and daily aggregation boundary evidence before any subdaily comparison. No FEMA or FY2025 data touched.
