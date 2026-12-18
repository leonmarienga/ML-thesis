# June 1995 Little Washita: same-network stress test

**Result:** The fixed square-root-area upstream rule reduced mean absolute error relative to persistence at all nine settings and relative to local trend at all six 3–6 h settings. It was not best at any 1 h setting. Unit scaling beat it in three longer-lead settings; full-area scaling lost to persistence in all six longer-lead settings. No rule promoted.

## Data and method

On December 18, 2026, downloaded the exact USGS [Cement CSV](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?f=csv&monitoring_location_id=USGS-07327447&parameter_code=00060&datetime=1995-06-01T00%3A00%3A00Z%2F1995-06-09T00%3A00%3A00Z&limit=1000) and [East of Ninnekah CSV](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?f=csv&monitoring_location_id=USGS-07327550&parameter_code=00060&datetime=1995-06-01T00%3A00%3A00Z%2F1995-06-09T00%3A00%3A00Z&limit=1000). Each contains 769 distinct approved quarter-hour discharge observations, no qualifiers and no missing timestamps in the inclusive acquisition envelope. The source files are preserved byte-for-byte, with hashes, time-series IDs and source modification timestamps in [audit.json](audit.json). Modification timestamps are archive metadata, not evidence of historical availability.

The [pre-value gate](REPORT.md) froze the June 2 00:00 to June 8 00:00 UTC exclusive decision window and comparison. As in the [1992 protocol](https://github.com/leonmarienga/ML-thesis/blob/63205dc140a04c63e11a7125c1b9f2c08abe70e0/research/physical/washita92_flow_increment/PROTOCOL.md), anchor predictions at latest emulated available downstream flow. Local trend adds the downstream increment over the preceding lead-length interval at that anchor. The three upstream alternatives add the corresponding upstream increment with scale 1, sqrt(232/62.3), or 232/62.3. Keep the original heuristic areas, not the historical report areas. Floor at zero. No parameter fit, lag search, time reconstruction, interpolation, or change to the prior comparator. All 576 decision timestamps qualify jointly in each setting.

| Imposed delay h | Lead h | Persistence MAE cfs | Local trend | Unit upstream | Square-root area | Full area |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 108.90 | 66.10 | 89.03 | 78.61 | 78.81 |
| 0 | 3 | 304.59 | 371.13 | 285.91 | 288.51 | 325.63 |
| 0 | 6 | 545.26 | 820.06 | 521.64 | 520.64 | 584.68 |
| 1 | 1 | 210.97 | 156.01 | 191.71 | 176.98 | 160.90 |
| 1 | 3 | 387.58 | 448.01 | 367.85 | 368.06 | 400.43 |
| 1 | 6 | 617.58 | 883.84 | 595.75 | 595.23 | 658.35 |
| 3 | 1 | 387.16 | 353.28 | 369.96 | 357.93 | 341.25 |
| 3 | 3 | 544.41 | 606.84 | 505.85 | 489.29 | 510.78 |
| 3 | 6 | 734.59 | 994.47 | 725.10 | 730.80 | 823.29 |

The square-root rule's longer-lead MAE reductions relative to persistence range from approximately 0.5% to 10.1%. At fresh 1 h, local trend is better by 12.50 cfs. The 6 h, 3 h delay result is particularly weak: square-root scaling saves about 3.79 cfs against persistence, while full-area scaling adds about 88.70 cfs. The full metrics include signed bias, RMSE and worst absolute error; mean error does not establish threshold or peak performance.

Dates do not overlap 1992, but these are the same stations and an outcome-informed high-flow discovery case. The 5,184 comparison rows are overlapping timestamp/setting combinations from one event, not independent replicates. Imposed synchronous delays do not authenticate access at the time. This does not show decision-time forecast utility, cross-watershed transfer, or effects on allocation, damage, funding or need. No FEMA or FY2025 data accessed.

## Reproduction

Run `python replay.py && python verify.py` here. The second program verified 25,920 predictions and 180 metric values using independent array offsets and compensated summation. The [archived compressed ledger](predictions.csv.gz) expands to `predictions.csv` (SHA-256 `45fc3f9ee2a75f87b2b692f4146968fbf89fc5e35d736c5fb48ea9ac92876f54`). Compare the regenerated ledger exactly before reuse. A next scientifically distinct test would lock event selection in a separate watershed before inspecting outcomes and distinguish true receipt timestamps from imputed delays.
