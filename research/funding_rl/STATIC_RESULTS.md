# Static funding controllers v1: sampled reward learning did not beat matched controls

**Result.** On the same 376 historical declarations, the prespecified sampled model selector had **$26.892M MAE versus $19.918M** for the full-information selector using the same context and action set. The sampled correction had **$73.295M versus $48.516M** for the matching full-information correction. Both primary sampled-minus-full differences were unfavorable. Static reward learning did not improve on the matched alternatives in this experiment.

## Primary comparisons

Dollar MAE in millions. Positive change is worse for sampled learning. Intervals resample 325 episode clusters and use the locked Bonferroni-adjusted 97.5% level for the two primary comparisons. This is conditional uncertainty on an already examined historical cohort, not independent prospective validation.

| Prespecified comparison | Sampled MAE | Full-information MAE | Difference | 97.5% paired interval |
| --- | ---: | ---: | ---: | ---: |
| Shared model selection, primary seed | 26.892 | 19.918 | +6.975 | +0.031 to +26.739 |
| Prediction correction, primary seed | 73.295 | 48.516 | +24.779 | +8.569 to +49.051 |

The signs survived dropping each of the 11 catastrophic episodes in turn. The selector's delta fell as low as +$0.476M after deletion; the correction delta stayed +$22.969M to +$24.858M. These are influence checks on the same cases, not uncertainty intervals.

## Baselines, seeds, and tail trade-offs

| Policy on the fixed-router v1 cohort | Overall MAE ($M) | Tail MAE ($M; 13 cases) |
| --- | ---: | ---: |
| Forward specialist recipe, fixed v1 router | 88.095 | 711.866 |
| Fixed, OOF-chosen model | 19.864 | 554.112 |
| Global training median | 19.935 | 555.079 |
| Full-information selector | 19.918 | 553.888 |
| Shared sampled selector, primary seed | 26.892 | 748.987 |
| Separate-band sampled selector, primary seed | 26.907 | 748.987 |
| Full-information multiplier correction | 48.516 | 489.293 |
| Sampled multiplier correction, primary seed | 73.295 | 621.040 |
| Supervised bounded median log-residual correction | 74.528 | 696.586 |
| Sampled discrete amounts, primary seed | 20.011 | 554.998 |

The full-information selector was $0.053M worse than fixed OOF choice on average (descriptive paired 95% interval +$0.005M to +$0.104M). Its small difference from the global median was inconclusive. The primary sampled discrete amount learner was worse than the median by $0.077M (descriptive 95% interval +$0.025M to +$0.138M); its modest tail difference is not a tail improvement claim. Correction substantially reduced error against the weak v1 routed specialist but still did not approach the fixed all-case estimator on pooled MAE. Its lower tail error is a trade-off, not a validated model replacement. The continuous supervised residual arm has a different action class; it does not isolate a pure supervised-versus-reward mechanism.

Across all five seeds, overall MAE ranges were $19.938M–$26.987M for shared sampled selection, $19.924M–$26.907M for separate sampled selection, $56.256M–$73.295M for sampled correction, and $19.938M–$20.022M for sampled discrete amounts. No best seed was selected. Separate versus shared selection at the primary seed differed by +$0.015M (95% descriptive interval −$0.009M to +$0.037M). Upper predicted bands had fewer than ten OOF episodes in every pool, and consequently used shared fallback rather than separately learned policies. This is not six independent agents.

## Interpret the router difference properly

The fixed metadata router used here classified 173/376 correctly (46.01%). It flagged 10 of 13 actual ≥$50M rows and raised 35 false alerts. It is **not** the archived nested metadata router supplying RL-01, which yielded $32.179M for the original forward-adapted specialist amounts. Therefore **do not** compare $88.095M to that archival anchor as if the controller caused the change, or use the improvement against the weaker v1 baseline as a claim about the original architecture. Within v1, the amount error was $6.986M when the fixed router was correct and $157.218M when it was wrong; those subsets differ in case mix. [The route strata](route_strata.csv) are descriptive, not causal or oracle gains.

The sampled policies see training-only loss for the sampled action, unlike the full-information estimator that can compute every action loss from the observed historical label. The pilot tests that deliberately limited feedback and fixed exploration recipe, not every contextual bandit. Observed funding does not depend on the chosen prediction, so these are one-step prediction policies, not an MDP with authentic sequential action feedback. Feature availability and target vintage are not independently authenticated. No result was promoted and no downstream real effectiveness is implied.

## Reproduction

Use the RL-01 pinned environment and the previously frozen [OOF inputs](OOF_LEDGER.md) and [protocol](STATIC_PROTOCOL.md). For example:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python static.py candidate_rows.csv oof_receipt.json STATIC_PROTOCOL.md rebuilt
    python -I -S verify_static.py rebuilt/static_results.json rebuilt/static_predictions.csv

Two local runs gave byte-identical results and predictions (runtime intentionally separate). The independent aggregation verified all 12,032 predictions (32 policies × 376), all and tail monetary scores, paired mean contrasts and catastrophic episode deletions. Gzip artifacts preserve the complete predictions and numerical receipts with no timestamp in the compression header. One observed run took 3.86 seconds of elapsed time on the managed cloud with one BLAS/OpenMP thread each; this is not a general throughput estimate.

- Uncompressed predictions SHA-256: `924c9540b37b1ebccf700a86d6f9d7059dc360f47468b35f4f82d0a03cc3361c`.
- Uncompressed results SHA-256: `5933ec99b5c3105d12ff7e56b4cc34eed51542f17b1783a5552058fcf60a3d91`.
- [Independent checks](static_checks.json).

Frozen Track A and the FY2025 outcome embargo remain unchanged. Next priorities: see whether the stronger archived nested routing design can be reproduced consistently inside early inner folds, compare the same fully supervised contenders under that route, and keep band-count and physical-feature sensitivity separate. No sequential RL until authentic vintages and a clearly defined timing decision are justified.
