# Archived wildfire growth: shrinkage helps on the retained rows; the synthetic prior fails
**Decision: do not adopt the synthetic prior or promote any forecast.** Improving on unshrunk persistence did not demonstrate a benefit from either simulated examples or the radial geometry relative to a matched simple alternative. A separate source-field check also found that the strict eligibility rule excluded every identifiable zero-to-positive transition in the three held years.

## Design
The [locked protocol and publisher hashes](https://github.com/leonmarienga/ML-thesis/commit/a30fe6c74ed4518f82215b97ebed4eb015b135f0) predate scoring. Fit coefficients on 2013–17 only; 2018–19 were descriptive, and 2020–22 were separately scored without tuning. The earlier 2023–24 constant-radial test informed the question but its years were not reused. All six predictions see the same two past cumulative areas and past fireday; the synthetic and real-only radial models share the grid and the age bins. The synthetic variant's subjective deceleration draws are training-only regularization of a simple area geometry, not fire simulations calibrated against independently observed fronts, authentic rows, or funding labels.

## Held-year results
Equal-fire mean absolute errors in hectares; aggregate over eligible days within each fire, then average fires equally.

| Year | Fires / archived fires | Eligible days / source rows | Zero | Area persistence | Constant radial | Real area scale | Real radial | Synthetic radial | Synthetic minus real radial, fire bootstrap 95% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 2020 | 24 / 38 | 149 / 372 | 1158.51 | 1082.80 | 1317.45 | 999.23 | 961.58 | 960.91 | [−96.15, +97.96] |
| 2021 | 371 / 406 | 6194 / 10051 | 440.23 | 425.05 | 583.79 | 362.48 | 373.27 | 395.55 | [+6.88, +37.90] |
| 2022 | 241 / 278 | 4207 / 6501 | 382.22 | 351.94 | 478.60 | 314.42 | 317.71 | 334.05 | [+2.69, +30.77] |

The hybrid reduced MAE against persistence by 11.26%, 6.94%, and 5.08%, respectively, and passed the positive-target safeguard. But it narrowly beat real-only radial in the small 2020 cohort with a wide interval, and both real-only comparators beat it in 2021 and 2022. It passed none of the three predeclared paired upper-bound checks. The simpler area shrinkage beat the real-only radial parameterization in 2021 and 2022. Bootstrap intervals are conditional on retained fires and do not account for year-level or multi-fire weather dependence. The test does not select a production model.

### Outcome-side reconciliation excludes restarts
The predeclared two-step integrity gate rejected 150, 3052 and 1742 of the original rows for nonreconciling areas (other exclusions and zeros are in `result.json`). No scored row in these years has positive target growth after exactly zero cumulative-area lag change. A labeled post-result check independently counted adjacent source rows with a zero published daily increment followed by a positive published increment: 47, 904, and 519. Every one had complete day keys but failed the target-side reconciliation, including cases that also failed on the previous step. This is measured exclusion, not evidence that fires fail to restart; the test cannot establish comparative error on such transitions. Do not retune a model on them or silently change the cohort after inspecting the results. Resolve the publisher field semantics on development years before considering a differently specified, independently evaluated comparison.

## Reproduction and scope
From this directory, run `python fetch.py sources.json sources`, then `python damping.py sources sources.json result-rebuilt.json` and `python audit.py sources sources.json result-rebuilt.json`. The primary replay was byte-identical (SHA-256 `953b7f6c3ff88e7ff621f091a3be164087694b26a1ba4aabec264e1c24920b11`); independent SQLite windows recovered all ten annual cohorts, all 30 reported primary score cells and all 189 training loss cells. `python restart_audit.py sources sources.json` reproduces the separately labeled transition diagnostic. No per-case archive rows are redistributed.

Source: [Canadian Fire Spread Dataset archive](https://doi.org/10.17605/OSF.IO/F48RY), v1.1 daily-summary archives, official revision 1 per file, checked by size and publisher SHA-256; see the [primary paper](https://www.nature.com/articles/s41597-024-03436-4) for satellite interpolation inside retrospectively constructed perimeters. No later outcomes, embargoed FEMA records, participant data, or benchmark paths were opened or changed. These spatially and temporally reconstructed areas are not independent ground truth, live feature availability, humanitarian need, or obligations. The fixed supervisor-review release remains unchanged.
