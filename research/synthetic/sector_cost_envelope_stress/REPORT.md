# Pooled versus sector-specific cost ranges under shared shocks

**Fictional method comparison, not a DFA price estimate.** Fix three toy task sectors and four ten-unit mission mixes. The three calibration reference multipliers per sector, in percent, are A 80/90/100, B 120/130/140, C 90/100/110. These are invented. A pooled interval applies the common min and max 80/140 to every task. A sector interval applies each sector's min and max to its own reference-cost units and adds the bounds. A third method adds one common ±10 multiplier-point shock to the sector envelope. All are deterministic envelopes, not statistical prediction intervals. No model selection from the held cells.

Test all four mixes and three shared cross-sector ranks at each unseen stress offset −10, 0, +10, +20 multiplier points. Shared rank is deliberately dependent; do not claim 48 independent missions. Outcomes in this fixture are aggregate contract-like costs, not signed obligations.

| Common shift | Pooled, width 600 | Sector-specific, width 200 | Sector + shared stress, width 400 |
| ---: | ---: | ---: | ---: |
| −10 | 11/12 | 8/12 | 12/12 |
| 0 | 12/12 | 12/12 | 12/12 |
| +10 | 11/12 | 8/12 | 12/12 |
| +20 | 10/12 | 4/12 | 8/12 |

The sector-only ranges are narrower but brittle under common shifts. The stressed sector range covers the entire declared ±10 grid here while narrower than pooled. With a +20 shift, the broader pooled method covers more of the designed cells than the stressed sector method. That is not a reason to pick pooled in general; pooling does not guarantee coverage when task mix or shared shocks change.

**Test contract:** `node verify.cjs` recomputes the published 48 rows. The endpoint formula agrees with exhaustive calibration combinations, separately including the pooled and shared-shock choices for all four mixes. Inputs fixed before the grid. Replaying fictional cells cannot tell us which method wins on real data.

An authentic test would use verified comparable task units and priced quantity agreements, avoid joining contract bids to initial FEMA obligations by declaration only, split by disaster episode and procurement vintage, estimate task and pooled alternatives on training only, and keep uncertainty when unit prices or workloads are unknown. Correlated shared mobilization charges should be identified and counted once, rather than implicitly charging each sector the same mobilization. Bids received after the prediction cutoff may validate later procurement costs, not initialize a decision-time feature. No rates inferred for the 828 missions, no FY2025 outcomes or Track A access, no promotion or release change.
