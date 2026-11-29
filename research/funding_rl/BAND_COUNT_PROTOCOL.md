# Pre-score protocol: monetary band-count sensitivity v1

Ask whether 3, 4, 6 or 8 fixed funding bands, or 6 data-derived bands, change monetary error under the same target-blind architecture. This is a separate exploratory study on previously examined FY2019–24 outcomes, not a revised archived-router parity criterion. Keep all FY2025 outcomes closed.

## Fixed candidates (USD boundaries, lower inclusive)

- Three: 100,000; 50,000,000.
- Four: 100,000; 1,000,000; 50,000,000.
- Six: 100,000; 1,000,000; 50,000,000; 200,000,000; 500,000,000 (historical boundaries only).
- Eight: 10,000; 100,000; 1,000,000; 10,000,000; 50,000,000; 200,000,000; 500,000,000.
- Data-derived six: an explicit zero band, then five positive-dollar bins with linear-interpolated 20/40/60/80% quantiles of positive amounts in the current outer training set. Require strictly increasing positive cuts; otherwise mark the arm blocked. Equality belongs to the upper bin.

## Matched fitting and validation

Use the same historical 912 non-Biological workbook cohort, 376 held declarations over FY2019–24, and the same episode-purged split functions as RL-01. Use the eight allowed static metadata fields only. Fit all preprocessing on training rows only, using the existing pinned design. In each arm use an 80-tree ExtraTrees router, min leaf 6, maximum features .8, balanced class weight, seed 20261117, one thread. Pad absent-class probabilities with zero and route by argmax with lowest-band tie.

All positive amount specialists use the same 160 ExtraTrees log1p model, min leaf 3 and seed 20261117. If a band has fewer than 15 positive training rows or ten independent positive groups, use the train-band median; an empty band uses its training-defined lower bound but has zero route probability. When a fitted band contains zeros use the same logistic hurdle, C=.25 and threshold .50. All-zero bands forecast zero. Clip to training-defined chosen band bounds, never the held amount. Do not customize architectures by partition. Report model fit count, tail support and fallback usage; no hyperparameter search.

Controls are the unconditional training median, an unsegmented 160-tree log1p ExtraTrees regressor, and a zero/positive hurdle with the same logistic and 160-tree model fitted on positive targets. Clip global models to the training maximum. Save all folds and individual predictions. Require held-label mutation invariance. The known-band oracle is a separate diagnostic, using held labels only in evaluation.

## Primary analysis

Paired dollar MAE contrasts: 3, 4, 8 and data-derived six each minus fixed six. Use 2,000 episode-cluster resamples, seed 309917, and 98.75% Bonferroni intervals for the four primary comparisons. Report overall, true-dollar tail ≥$50M, by year, MAE, RMSE, median absolute error, R² where defined, log error, signed bias and leave-one-catastrophic-episode-out influence. Separate within-arm exact-band confusion from a common comparison using fixed historical dollar bins of predicted amounts; do not compare raw band accuracy across different definitions. Report no model promotion, no independent confirmation, no verified outcome-vintage clock and no humanitarian effect.
