# Can upstream discharge changes help estimate downstream flow?
**Development only; 1992 Little Washita, one already examined episode.** Tested whether the recent Cement flow increment improves an estimate at East of Ninnekah relative to local persistence and local trend. This is a measurement-time emulation with imposed equal delays, not a forecast made in 1992.

[USGS Cement](https://waterdata.usgs.gov/monitoring-location/USGS-07327447/) and [East of Ninnekah](https://waterdata.usgs.gov/monitoring-location/USGS-07327550/) give 62.3 and 232 square miles. These are the modern catalog values; the [Washita '92 ARS report](https://www.ars.usda.gov/ARSUserFiles/80420510/SoilMoistureProgram/chap3.pdf#page=1) describes historical areas of 62 and 222. Use the modern catalog only to define two heuristic multipliers, not as evidence of exact effective 1992 drainage areas. Timing and data restrictions carry over from the [subdaily audit](../washita92_subdaily/REPORT.md).

| Imposed delay (h) | Lead from decision (h) | Persistence MAE (cfs) | Local trend | Unit upstream | Square-root area | Full area |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 49.81 | 18.89 | 39.70 | 38.96 | 51.20 |
| 0 | 3 | 146.10 | 118.31 | 101.62 | 71.56 | 99.28 |
| 0 | 6 | 308.28 | 388.13 | 224.09 | 183.08 | 255.06 |
| 1 | 1 | 97.56 | 53.29 | 85.27 | 74.33 | 68.18 |
| 1 | 3 | 193.63 | 143.96 | 146.03 | 106.28 | 100.13 |
| 1 | 6 | 358.46 | 433.65 | 277.39 | 238.20 | 286.95 |
| 3 | 1 | 188.30 | 145.40 | 173.67 | 160.70 | 137.16 |
| 3 | 3 | 285.65 | 228.50 | 231.36 | 185.72 | 142.46 |
| 3 | 6 | 450.40 | 526.19 | 380.47 | 349.83 | 370.85 |

On shared support within each row, square-root-area transfer lowered MAE relative to persistence in all nine and relative to local trend at every 3- and 6-hour lead. Local trend was much stronger at the shortest lead with fresh data. Full-area scaling had better MAE than square-root scaling for 1h-delay/3h-lead, but worse worst-case error (939 vs 608 cfs); it had worse MAE, RMSE and worst error than square-root scaling at 3h-delay/6h-lead. A post hoc local-trend variant extrapolating over lead plus delay rather than lead alone again wins at 3h-delay/1h-lead (130.36 vs 137.16 cfs for the best upstream rule). A recommendation changes with the metric, horizon, assumed telemetry delay and baseline. The compared row sets change across leads/delays; claims are within-row contrasts only.

**Disposition:** no promotion. 2,259 timestamp combinations reflect overlapping measurements from one already observed event, not 2,259 replicates. No hydraulic travel time, stage, inundation, road passability or response availability is inferred. Establish stream connectivity, authenticated vintage and receipt delays, lateral inflows and independent events before a forward comparison; include lag-adjusted local-trend and routing baselines. No funding records or FY2025 outcomes used.

**Reproduce:** from this directory run `python build.py ../washita92_subdaily/series.txt && python verify.py ../washita92_subdaily/series.txt`. The independent Decimal verifier reconstructs every emulated decision timestamp, eligible comparison, prediction and all 45 summaries. Two complete builds were byte-identical. Read `VALIDATION.txt` for the post hoc diagnostic and ledger fingerprint.
