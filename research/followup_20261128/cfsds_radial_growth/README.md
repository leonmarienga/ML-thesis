# Constant radial wildfire growth did not beat area-increment persistence

This bounded physical-model pilot uses two publisher-pinned daily-summary archives from Barber et al.'s [Canadian Fire Spread Dataset](https://doi.org/10.17605/OSF.IO/F48RY), with the [peer-reviewed method](https://doi.org/10.1038/s41597-024-03436-4) and the [repository version notice](https://osf.io/download/8fe4u/). Use the pinned v1.1 files with November 2025 OSF modification timestamps, not the original article's narrower 180 m and >1,000 ha coverage description. The version notice describes the 90 m, >500 ha expansion, includes 2023/2024, calls the release beta and mentions prior topology problems. This study uses retrospective mapped estimates, not observed head-fire velocity or operational forecasts.

| Season | Fire IDs scored / available | Matched target days | Persistence equal-fire MAE (ha) | Constant-radius-rate MAE (ha) | Error increase |
|---|---:|---:|---:|---:|---:|
| 2023 | 582 / 621 | 14,098 | 596.86 | 714.76 | 19.75% |
| 2024 | 340 / 372 | 7,637 | 528.08 | 728.98 | 38.04% |

The alternative failed the fixed 5% improvement gate in both years. It always adds a nonnegative acceleration term to yesterday's area growth. That mechanical increase is the implication of a constant equivalent-circle radial advance, not evidence that the heterogeneous landscape actually propagates at constant speed. Suppression, fuels, wind, containment and changes in which perimeter portions burn can all violate it. The result rules out promoting this fixed heuristic on the examined archive, not physics-informed transfer in general.

The same triplet filter applied to both forecasts. It preserved explicit zero-growth targets (7,966 and 4,003) and never imputed missing days. There were no repeated cross-year source IDs and no duplicate source fire/date keys. However, **6,385 and 4,152** candidate rows did not pass the predeclared cumulative-versus-daily reconciliation and **1,234 and 736** rows lacked a full triplet, often at series starts. We did not repair or relax the check. Reconciliation uses the target row only to assess whether its archived measurement is internally interpretable; it is not an inference-time screening rule and may limit representativeness. CFSDS derives progression partly from episode-wide interpolation of satellite detections and reference perimeters. No claim is made that a previous day's archive row was accessible unrevised at a real forecast origin. These are Canadian physical product labels, not unmet need, property loss, historical funding or a proxy for the reserved cohort.

## Replay

Fetch only the two [2023](https://osf.io/download/tdw2p/) and [2024](https://osf.io/download/wmuhs/) files using their immutable product hashes checked by the code. No archive weather columns are used: those aggregates depend on which pixels are marked as burned that day. No full source, derived row data, or unverified metadata are redistributed here.

```bash
curl -fL 'https://osf.io/download/tdw2p/' -o tdw2p.bytes
curl -fL 'https://osf.io/download/wmuhs/' -o wmuhs.bytes
python -I -S pilot.py . replay
python -I -S verify.py . replay
cmp result.json replay/result.json
sha256sum replay/case-errors.csv
```

The comparator and target eligibility are in the [protocol](PROTOCOL.md). Scoring applies only the fixed persistence/radial equations; no training, tuning, weather joins, FEMA data or FY2025 records enter. Report the result as a negative baseline and do not reoptimize on these two inspected seasons. A new physical test should require independent authentic perimeter geometry and explicit observation intervals, or predeclare and verify a past-only slowdown model on earlier untouched seasons before repeating external tests. A synthetic candidate should not be selected by matching this archival test set.

Two isolated Python builds matched byte-for-byte. Independent SQLite used the algebraically equivalent baseline plus twice the squared change in square-root area; it matched both paired counts, both per-fire mean absolute errors, and the failed decision to relative tolerance 1e−12. Rebuilt case-error SHA-256: `54eb4a2c91500a007300bfaffe0d1d3beb761574d6b1fd4b238bb5df587aa44c`.
