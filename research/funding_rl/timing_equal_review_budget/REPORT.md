# Declaration and +72-hour rare-funding screens at equal workload

**Exploratory archived comparison, not independent confirmation or a decision-time test.** The 376 FY2019–24 predictions and 13 known ≥$50M outcomes are the same already examined [frozen timing cohort](https://github.com/leonmarienga/ML-thesis/tree/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/follow_up/results/timing). No retraining. Compare the published argmax rule with a separate fixed-review policy: rank the summed probabilities for bands 4–6 within each fiscal year, review the top ceil(10% × year size), and break exact ties by ascending numeric declaration ID. The same 40 reviews apply to each model; no probability threshold or quota was optimized. Full-year ranking is a retrospective batching assumption, not a real-time queue.

| Information set | Argmax ≥$50M: found / alerts | Equal review: found / alerts |
| --- | ---: | ---: |
| Declaration metadata | 10/45 | 11/40 |
| Declaration action-date proxy | 10/44 | 11/40 |
| +72 h action-date proxy | 9/23 | 13/40 |

The denominator for recall is **13** in all rows. With argmax, metadata and +72 h share seven positives; metadata alone catches three, +72 h alone two, and both miss one. Under equal workload, +72 h retains all 11 positives found under either declaration arm and catches two more, both in FY2022. Excluding FY2022, the equal-workload recall is identical (10/10) for all three. The exact tie across the FY2019 +72 h cutoff cannot change the number of positives found. Precision at 40 reviews is 27.5% versus 32.5%. There is no contradiction with the lower raw late recall: argmax and top-quota ranking are different decisions.

**Interpretation boundary.** The later input uses action dates from present archived records, not authenticated release or receipt clocks. The gain depends on two historical positives and whole-year ranking. Do not call 13/13 validated performance, infer real-time staffing benefit, claim improved dollar predictions, or treat the 80% goal as passed independently. Keep the catalogue distinction between the forward archive, the final-information retrospective controls and frozen outcome-conditioned Track A. Workstream continuation should seek untouched episodes with comparable signed obligations and as-issued inputs, and a realistic online work queue. All FY2025 outcomes remain embargoed.

Reproduce: `node audit.mjs decision_time_matched_predictions.csv > result.json` using frozen source blob `071392b8d0d902751b5ee2513a0e080bb5379f14`. Year/roster validation and exact cutoff tie bounds are in the script. A separate count-of-outrankers check reproduced 11/11/13 without sorting. No declaration identifiers are written to the aggregate output.
