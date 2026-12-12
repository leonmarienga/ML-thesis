# Bellinge: Årslev rainfall did not improve the primary archived inlet forecast

**RQ2, 12 December 2026.** In a two-fold, train-before-test comparison, Årslev trailing rainfall with the predeclared 10-minute lag slightly worsened height-history error in both held years. Persistence had the lowest complete-sample MAE in both years. No candidate is promoted. The remote rain source remains useful as an archive-provenance example, not as a validated prediction feature.

## Locked comparison

[Protocol](PROTOCOL.md) was committed before parsing outcome levels for the pilot. Predict the change in directly recorded Bellinge G71F05R inlet level from t to t+10 minutes (cm). Persistence predicts no change. Both ridge models use the same three height-history terms; the augmented model adds only the prior 30-minute precipitation sum from DMI 06126 Årslev, about 10 km away. Features are standardized on training observations only. The clock assumptions, sources, static archive extraction (no pickle execution), and inability to establish contemporaneous delivery are documented in the [Årslev source audit](https://github.com/leonmarienga/ML-thesis/blob/48514bb10e21ffffb1ffdc3b0d4533301eecbcbc/research/physical/bellinge_aarslev_gate/REPORT.md). The [raw-level audit](https://github.com/leonmarienga/ML-thesis/blob/828d9765552c11a634da4722076919374c62d40e/research/physical/bellinge_raw_overlap/REPORT.md) pins the full raw member. No later level enters the regressors; recorded t+10 is used only as the label. All comparisons share a single matched roster including all lag variants and measured height history.

| Held year | Test rows | Wet rows | Persistence | Level only | +rain 0 min | +rain 10 min (primary) | +rain 20 min |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 17,562 | 1,051 | 0.34662 | 0.35404 | 0.35864 | 0.35544 | 0.35371 |
| 2019 | 16,477 | 935 | 0.33492 | 0.35809 | 0.36651 | 0.35926 | 0.35605 |

Values are complete-sample MAE in cm. Training was 2016 for 2017 (17,035 rows), and 2016–2017 for 2019 (34,597 rows). The 1,440 repeat level records in 2019 contributed no additional observations. A separate one-week calendar block lacked matched anchors in 2019 and is retained in the block resampling. There is no imputation.

Primary rain minus level-only MAE was **+0.00141 cm** in 2017 and **+0.00117 cm** in 2019. Equal-year paired contrast was **+0.00129 cm**, with descriptive calendar-block bootstrap percentiles **[+0.00072, +0.00197] cm**. These differences are only hundredths of a millimetre in aggregate MAE; they do not express sensor accuracy and are not practically meaningful. Positive-rain anchors account for 6.0% and 5.7% of the two held samples. In that fixed subset the level-only model beat persistence (1.14 vs 1.39 cm; 1.30 vs 1.60 cm), but the primary rainfall term still increased error (+0.00734/+0.00193 cm). At 20 minutes, adding rain slightly beat level-only in the complete sample, but still lost to persistence in both years. This is a declared sensitivity, not a reason to reselect the lag.

## What this establishes

This result is bounded to one inlet, one remote rainfall station, three summer archives, one horizon and one fixed linear feature set. It does not rule out spatially local rainfall, other horizons, or physical simulation. Calendar blocks do not create independent disaster episodes, and 2019 is not new external confirmation for the thesis. Original release and receiving-clock evidence remains missing. No surface flooding, humanitarian need, FEMA obligation, or operational alert performance is inferred.

## Reproduce

From the experiment directory, use Python 3.11+ and NumPy 2.3.5:

```sh
OPENBLAS_NUM_THREADS=1 python pilot.py RAW_GATE_DIR AARSLEV_GATE_DIR PARENT_MASK_JSON
```

Use the raw member and private mask from the parent raw audit, and the unmodified `audit.py` and verified downloaded weather inputs from the Årslev audit. The pilot checks the raw member and executes only the hash-pinned **research code** from that audit; neither Python pickle nor raw data is published. Independent solver agreement and deterministic replay are recorded in `VERIFICATION.txt`. No Track A or FY2025 reads.
