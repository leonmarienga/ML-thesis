# Funding band-count sensitivity: fewer fixed bands reduced error against the fixed-six arm

The pre-locked [protocol](BAND_COUNT_PROTOCOL.md) compared the same target-blind classifier/specialist recipe under different monetary bins. This is **not** the original archived nested router or frozen Track A. All 376 historical held declarations were matched across all arms and had already been examined in earlier work. No FY2025 outcome was used.

| Arm | Overall MAE ($M) | MAE in 13 cases ≥$50M ($M) | Amount predicts ≥$50M: hits / false alerts |
| --- | ---: | ---: | ---: |
| Three fixed | 30.118 | 534.200 | 11 / 27 |
| Four fixed | 30.689 | 521.272 | 10 / 29 |
| Six fixed | 88.095 | 711.866 | 10 / 35 |
| Eight fixed | 86.683 | 714.603 | 9 / 35 |
| Six fold-derived quantile groups | 20.583 | 510.849 | 3 / 5 |
| Unsegmented log Extra Trees | 19.728 | 548.335 | 0 / 0 |
| Global training median | 19.935 | 555.079 | 0 / 0 |
| Global zero/positive hurdle | 19.508 | 525.012 | 3 / 2 |

The best observed pooled MAE was the simple global hurdle; the lowest observed tail MAE among primary predicted routes belonged to the quantile model. No significance comparison against those separately listed controls was preregistered. The three-band arm flagged more catastrophic obligations at the expense of many more false alerts. Neither error nor alert trade-offs establish humanitarian effectiveness.

## Locked paired contrasts

Each row is the named arm minus fixed six, in millions of dollars. The 98.75% episode-paired intervals use the four-comparison Bonferroni adjustment. Negative differences favor the alternative within this retrospective study.

| Contrast | MAE difference | 98.75% descriptive paired interval |
| --- | ---: | ---: |
| Three fixed minus six fixed | −57.978 | −114.933 to −16.045 |
| Four fixed minus six fixed | −57.407 | −114.212 to −16.253 |
| Eight fixed minus six fixed | −1.412 | −7.000 to +4.139 |
| Quantile six minus fixed six | −67.513 | −126.263 to −24.346 |

The fixed six oracle had $12.063M pooled MAE, versus $18.617M under the fixed three oracle. That ranking is the opposite of the predicted-route comparison. This illustrates that bin granularity and the ability of this particular router to distinguish bands both matter. Oracle assignment directly uses held obligations and is not deployable. The study does not establish a causal decomposition of misrouting, and losing to the global hurdle here is not proof that the original historical router is unnecessary. It also does not settle how physical predictors or a different independently verified router might affect the comparison.

## Verification and reproduction

The source guard admits only FY2010–24. Held labels for 376 cases were replaced in a test fixture without changing any predicted probabilities or values. The independent aggregation checks all 4,888 case–arm predictions, 26 all/tail MAEs, all 13 common-dollar confusion matrices, four primary paired means, and all 44 catastrophic episode deletion checks. The 13 arms include five evaluator-only oracles. Full metrics, raw probabilities, fiscal-year metrics, fold membership, training support and fallback counts are retained.

Use the local scope Python 3.12.14, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and scikit-learn 1.8.0 (not the isolated CI-wheel diagnostic environment), and the three prescribed inputs from the archived OOF recipe. Then:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python band_count.py pins BAND_COUNT_PROTOCOL.md rebuilt
    python -I -S verify_band_count.py rebuilt/band_predictions.csv rebuilt/band_results.json

The deterministic gzip counterparts provide exact replay targets. Uncompressed predictions SHA-256 `fab1c877f7c62079f4d6131bb7aa7e37aa0ee5a2d80c39ed3fb5979cac39d126`; uncompressed results `17862e48ccaa0948f112d3d72ded0e855f8308a42344a3e48c441ccf5a3d15ba`. Predicted amounts are eventual-workbook proxies, not verified decision-time outcomes or need. No model was promoted.
