# Informative perimeter observations can reverse synthetic wildfire model rankings

**Disposition:** executed, reproduced and independently score-checked; fictional counterexample only. No candidate was promoted.

## Results

All 36 factorial cells were retained. Losses below are weighted absolute area errors, in arbitrary squared radial units, not acres. Smaller is better.

| Evaluation target | Persistence | Half prior rate | Full prior rate | Lowest error |
| --- | ---: | ---: | ---: | --- |
| Complete 24-hour target | 35.83 | 48.67 | 63.17 | Persistence |
| Independent half-sampling, 24 hours | 35.83 | 48.67 | 63.17 | Persistence |
| Informative observations, 24 hours | 68.22 | 63.94 | 59.11 | Full prior rate |
| No halted cases observed at 24 hours | 122.80 | 84.30 | 40.80 | Full prior rate |
| Next observed perimeter, mixed 24/48 hours | 94.94 | 63.89 | 72.06 | Half prior rate |
| Halt at 24 hours, same anchors, 24-hour target | 0.00 | 38.50 | 82.00 | Persistence |
| Halt at 24 hours, same anchors, 48-hour target | 88.67 | 61.33 | 95.33 | Half prior rate |
| Complete 48-hour target | 132.83 | 87.28 | 92.94 | Half prior rate |
| Oracle inverse weighting, informative 24-hour observations | 35.83 | 48.67 | 63.17 | Persistence |

Full prior rate loses to persistence by 27.33 on the fixed target but wins by 9.11 in the selectively observed fixed-horizon subset. Expected observation mass is 54/144 for the selective fixture; the table's 36 factorial cells are not independent fires. No posterior uncertainty or sampling p-value is implied by the exact arithmetic.

The always-observed mixed-horizon comparison changes the target even without dropping any anchor. It delays only the halted stratum (two thirds of original mass); persistence loses 59.11 units relative to its own complete 24-hour score. The comparison of the *same halted anchors* demonstrates that a different target horizon can alter model ranking without selecting a different starting population. At issue time the actual reflight time is not known; the comparison is not a 24-hour forecast result. The full-population 48-hour row is separate, not a correction to the reflight row.

Known-probability reweighting exactly reverses the full-support observation weighting in expectation; it is an algebraic check, not an estimator validated from sample data. If halted events are never observed, the overlap assumption fails and the checker refuses recovery. In authentic data, future growth is unknown when flights are prioritized and can influence the observed archive through cues not represented in the dataset; do not assume missingness is ignorable or that the fictional selection probabilities are authentic estimates.

## Interpretation and next gate

The two mechanisms are distinct: selection of which fixed-horizon outcomes are scored, and substitution of an eventual measurement horizon for the fixed-horizon target. For real fire model comparisons, declare issue and valid times before matching, enumerate anchors with and without a match, report coverage by incident and horizon, and present adjacent-perimeter results as a separate retrospective analysis. A corroborating measurement source or archived scheduling/receipt evidence would help assess which anchors are systematically missed. Match all candidates to the same eligible anchors; use incident-separated development and holdout, not individual perimeter pairs. This fixture neither establishes authentic area-forecast gain nor turns severity into a funding or humanitarian-need label.

## Reproduction

In two empty output directories run `python -I experiment.py OUTPUT_DIR`; the results should be byte-identical and match the committed CSVs. Run `node check.mjs OUTPUT_DIR` for an independent arithmetic formulation of all 36 cells and nine score rows. An intentional change to the population mass was rejected. See [protocol](PROTOCOL.md) and [SHA-256 manifest](SHA256SUMS). Protocol digest was recorded before execution. No authentic outcomes, FY2025 declarations, participant data, or frozen Track A artifacts were read.
