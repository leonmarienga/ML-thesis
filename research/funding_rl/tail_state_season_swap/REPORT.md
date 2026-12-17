# Do synthetic state-and-season variations help the highest two funding bands?

**Not in this test.** Matched donor repeats correctly called one of three $500M+ cases in the already examined FY2019–24 archive. The synthetic tuple-swap arm called none correctly, matching the real-only control. No arm correctly classified the single $200M–$500M case.

| Arm | Band 5 true / all calls | Band 6 true / all calls | ≥$200M AP | ≥$500M AP | ≥$200M caught at fixed review load | ≥$500M caught at same load |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Real observations only | 0/0 | 0/0 | .1305 | .2511 | 4/4 | 3/3 |
| Matched exact repeats | 0/7 | 1/1 | .1641 | .4205 | 4/4 | 3/3 |
| Training-only state/month swaps | 0/7 | 0/1 | .1104 | .1327 | 4/4 | 3/3 |

The held positive counts for exact recall are one for Band 5 and three for Band 6 regardless of calls. Precision is undefined when nothing is called. Separate threshold rankings select 40 review slots each (ceil 10% per year); the reported catches do not imply perfect exact class routing, high precision, or identical selected records.

The [frozen protocol](PROTOCOL.md) tests a narrow augmentation hypothesis: historical upper-band training exposure might become less geography-specific if categorical state and season travel together, with context borrowed from another earlier episode in the same hazard and declaration type. This is not a physical simulator and does not assert that a donor's actual class would persist in that other context. No synthetic funding amounts, claims of historical records or added independent episodes. Every synthetic exposure had a corresponding repeat of the authentic donor to control the count. Preprocessing was learned from authentic training rows only. No classifier was selected after scoring.

The [original cohort](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/research/results/hazards/cohort_features.csv) and [outer rosters](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/research/results/forward/forward_training_roster.csv) were hash-locked and their temporal/episode purge was independently rederived in the runner. The *same 376 archived held rows* were used for every arm. Only six to eight upper-band donor episode IDs were used in each fold and 18–24 training examples added; six of the 117 fold-specific swapped feature vectors matched a vector already in authentic training. A distinct feature vector remains a derivative, not another independently observed disaster. Metadata availability remains retrospective. Nondetection and the very small positive counts do not establish that alternatives are impossible.

Reproduce using Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python score.py /path/to/pinned_inputs out`, then `python verify.py`. Two runs were byte-identical for [summary](out/RESULTS.csv), [source counts](out/PROVENANCE.csv) and [predictions](out/SCORES.csv); separate tie-aware ranking code verified 36 summary checks. No model promotion or FY2025 data access. The next viable synthetic experiment should use physically justified, time-available inputs and hold out independent authentic episodes, instead of tuning tuples or ratios against these same four historical positives.
