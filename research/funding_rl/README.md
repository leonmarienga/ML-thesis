# RL-01: forward specialist anchor

This is the exact forward **adaptation of the original specialist recipe**, not a new test of the target-conditioned frozen benchmark and not an RL result. The [companion ablation independent check](https://github.com/leonmarienga/ML-thesis/tree/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/matched_ablation_replay) already covers the KNN alternatives; they are not rerun here.

Refit the archived low-band hurdle and three lower-band amount components (including the low-band hurdle component), and use fold medians in the sparse upper bands. The model functions and split are from [the original forward adaptation](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/analysis/thesis_rare_event_followup.py). The archived earlier-only metadata router probabilities were joined by case ID, not re-fitted; actual bands do not enter the primary prediction path. The known-band diagnostic is labeled oracle in the individual predictions and must never be deployed or used to train a selector. The target is the prior eventual-workbook proxy, not verified decision-time labels or need.

| Amount model on the same 376 historical held cases | Overall MAE ($M) | MAE on 13 cases ≥$50M ($M) |
| --- | ---: | ---: |
| Nested metadata | 19.912 | 547.793 |
| Routed original forward-adapted specialists | 32.179 | 710.519 |
| Same router, band medians | 32.220 | 712.249 |
| Unconditional train median | 19.935 | 555.079 |
| Oracle known band, same specialists (diagnostic) | 12.063 | 334.478 |

All 1,880 selected case-variant predictions matched their archived values within $0.01 (largest difference $1.87 × 10⁻⁹). Fold-local amount support matched the archived support table. These rows provide a reproducible baseline but did not give a new independent result or promote any architecture. The full registry specifies next steps and controls.

## Reproduce
From Git commit `ac0d631f2e130cd7020f1c6d249882afce198d74`, obtain the exact files pinned in [baseline.py](baseline.py). Put the two Python files from `analysis/`, `cohort_features.csv` from `research/results/hazards/`, `forward_predictions.csv` from `research/results/forward/`, and three named CSVs from `research/follow_up/results/rare_event/` together in `pins`. Do not download an embargoed roster. The runner checks all seven Git blob IDs, then checks input year limits before modeling. It reproduces the exact pinned split and specialist functions without running unrelated extreme-value and conformal analyses. Use Python 3.12.14 with NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python baseline.py pins rebuilt > rebuilt_metrics.json
    cmp baseline_metrics.json rebuilt_metrics.json
    cmp predictions.csv rebuilt/predictions.csv
    cmp roster.csv rebuilt/roster.csv

The replay computes overall, per-fiscal-year, hazard, band and tail metrics. The two metadata predictions from the archive do not establish first receipt, and this replay is not independent validation of the router. Keep frozen 830/912 Track A and all earlier archived work unchanged.
