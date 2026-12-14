# What the 91.01% historical routing result does and does not establish

**The 91.01% is arithmetically valid for the frozen reconstruction: 830 of 912 historical declarations matched their eventual funding band. It is not a validated forecast accuracy.** On the same 376 declarations used in the forward experiment, the archived Track A reconstruction matched 333 (88.56%); it still uses its original retrospective information and outcome-conditioned rules. Putting it on the same rows does not make the inputs or training protocol comparable.

Recomputed the results from the [frozen Track A ledger](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/results/track_a/all_912_immutable_overlay.csv) and the [matched timing predictions](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/follow_up/results/timing/decision_time_matched_predictions.csv). All eight forward-ledger variants and the matched archived Track A subset reconciled to the [published metric table](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/follow_up/results/timing/decision_time_metrics.csv). The 376 held declarations represent 325 recorded episode groups, including 13 declarations with eventual obligations of at least $50M.

| Information in the matched comparison | Correct bands | Accuracy | Macro F1 | Mean absolute dollar error | At least $50M captured / all predicted alerts |
| --- | ---: | ---: | ---: | ---: | ---: |
| Declaration metadata | 173/376 | 46.01% | 22.37% | $19.864M | 10/45 |
| Metadata + T0 mission-action proxy | 182/376 | 48.40% | 24.10% | $19.793M | 10/44 |
| Metadata + T+72h mission-action proxy | 241/376 | 64.10% | 30.86% | $19.460M | 9/23 |
| T+72h missions + recent advisory proxies | 242/376 | 64.36% | 36.66% | $19.580M | 9/23 |
| Final mission counts, retrospective only | 273/376 | 72.61% | 47.87% | $18.261M | 10/18 |
| Archived Track A, not the same model or protocol | 333/376 | 88.56% | 89.01% | $6.478M | 13/14 |

The last column is **correct alerts divided by all alerts**, not recall; its numerator divided by 13 gives recall. Comparing T+72h missions to metadata alone, 92 wrong bands became right and 24 right bands became wrong: a net 68, or 18.09 percentage points. Mean dollar error fell by about $0.405M (2.0%), not by 18%. At the models’ own alert volumes, the T+72h version raised fewer false alerts (14 versus 35) but missed one additional $50M case (four versus three). This is not a matched-capacity screening comparison. Always predicting the lowest band would be correct on 266/376 (70.74%), illustrating why band accuracy by itself can reward neglect of rarer bands. It says nothing about the comparator's dollar error.

Four historical Track A rules used the eventual held funding amount below $50M to decide whether to apply corrections; the [frozen interpretation and code references](https://github.com/leonmarienga/ML-thesis/blob/thesis/supervisor-review-20261128/THESIS_COMPLETION_CHECKLIST.md#historical-benchmark-interpretation) identify them. Some operational features also summarize later activity. The [mission timing audit](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/MISSION_T0_REDUCED_FEATURE_FINDINGS.md) documents that current records were filtered by action timestamp but their historical field editions were not recovered. Therefore 64.10% is a **historical result using 72-hour proxies**, not verified decision-time performance or proof that adding live assignments would improve a deployment by the same amount. Do not interpret the difference from Track A as the causal size of leakage. No new forecast, new held cases, labels from FY2025, or changes to the frozen metrics.

## Reproduce

Retrieve only the three exact pre-2025 tables above into one directory; they are not duplicated here. The checker validates their SHA-256 digests before reading data, rejects wrong fiscal years and duplicated case keys, matches outcome labels, and independently rebuilds accuracy, macro F1, dollar MAE and alert counts. It selects the first tied maximum, matching the archived classification convention.

```sh
python -I -B audit.py /path/to/three-tables | cmp RESULTS.json -
```
