# Score a refined funding band without confusing it with better coarse routing

## Fictional fixture
The hierarchy has three ordered parent bands, each split into two ordered children. This is **not** a change to either the frozen six-band declaration benchmark or the agency-focused seven-band mission study. A 120-case constructed ledger has three feature patterns and complete child labels. Two fixed parent probability forecasts are crossed with two fixed sets of within-parent probabilities. All forecasts are stand-ins, not models learned or tuned on these outcomes. No finance rows, agency values or proposed monetary cutoffs were used.

For an observed child y under parent g, the full probability is q(g) × r(y|g). Score every model on both the identical parent target and the identical refined target. On the same set of cases, child log loss equals parent log loss plus within-parent log loss evaluated at the true parent. The latter is a diagnostic of refinement, **not** evidence that an operational router knows that parent. The end-to-end child log loss is the deployable probability score. At a decision threshold coincident with a parent boundary, sum all probabilities beyond that boundary instead of comparing winning child labels.

| Parent probabilities | Within-parent probabilities | Parent log loss | Within-parent log loss | End-to-end child log loss | Parent accuracy | Child accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Anchored | Flat | 0.875810 | 0.693147 | 1.568958 | 65.83% | 46.67% |
| Anchored | Refined | 0.875810 | 0.630065 | 1.505875 | 65.83% | 46.67% |
| Shifted | Flat | 1.036798 | 0.693147 | 1.729945 | 35.00% | 23.33% |
| Shifted | Refined | 1.036798 | 0.630065 | 1.666863 | 35.00% | 36.67% |

On the anchored parent forecasts, refinement improves child log loss but not child accuracy, parent accuracy, or the fixed upper-parent Brier score (0.1595). The shifted/refined forecast is better within parent than anchored/flat, yet worse end to end. In the first feature pattern of shifted/refined, the summed probability chooses parent 2 (0.46 vs 0.45 for parent 1), while the single top child belongs to parent 1 (0.36 vs parent 2's highest child 0.299). A dashboard should specify whether it collapses probabilities or relabels top choices.

## Reproducibility and application
[Replay](replay.cjs) ran over all four fixed forecast combinations and rechecked normalization, the parent sums, the log-loss identity within 5e-15, and equality of fixed-boundary Brier under unchanged parent probabilities. `node replay.cjs | cmp - ledger.json` with the [frozen ledger](ledger.json) gives the same rounded outputs with a compatible runtime; this pass ran the hosted JavaScript, not a new native CLI. For alternate real monetary bins, freeze non-overlapping, exhaustive edges, folds, grouping, and cutoff; include prespecified fallback handling of empty/small child classes, preserve source bands, and score any claim of added value on identical held-out units at shared thresholds. Comparing raw accuracies across different target partitions does not establish improvement. This deliberately does not estimate real agency predictiveness, run the owner-side agency analysis, or revise the review archive. No FY2025 access.
