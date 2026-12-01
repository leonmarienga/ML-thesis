# RQ2 protocol: constrain the response rather than transfer a fixed simulator

Locked before training or evaluating the new fixture, 1 December 2026. This is a methodological follow-up to the synthetic reservoir-prior mismatch. A larger simulator ensemble may still be wrong. Test whether enforcing available-water limits during prediction is sufficient, and separate conservation from generalization. Not authentic streamflow or an independent field confirmation. No FEMA or FY2025 data.

## Fixed data design

Ten separately seeded repetitions; within each, four fictional mechanisms and one four-episode labeled local set per mechanism. Hold 96 independent episodes per repetition/mechanism, 48 from the training forcing distribution and 48 with higher pulse amplitudes and initial storage. Training discharges are noisy; held latent discharge is exact. Source-only ridge pretraining sees 256 matched linear, noiseless episodes per repeat. Training, source, held nominal and held shifted episodes use disjoint RNG namespaces. The new exact linear truth uses release fraction 0.35; nonlinear target truth has smooth rational saturation in the release fraction rather than the candidate's clipped-linear form; two-store truth has fast and slow pools and within-storm split varying with pulse intensity; fourth regime contains unobserved side inflow, excluded from all model inputs. The fourth tests a false budget, not a permissible unconstrained forecast. Candidate models must not access realized water availability beyond given initial stock and effective rain, including any side inflow. Future rain is known only by scenario construction.

## Frozen comparators

1. Target-only 24-feature zero-intercept lag ridge, penalty 1, from the same local data.
2. Same target-only ridge with causal sequential projection onto zero to available observable storage; no retraining or score-based choice.
3. Source-centered 24-feature ridge, prior weight 64 as in previous fixture.
4. Constrained recession fit. Tune one linear release rate on a fixed grid by per-episode MAE on noisy local training only.
5. Constrained storage-aware fit. Tune linear rate and slope of a storage-dependent release rule on a fixed grid by the same local objective, shrink slope via 0.05 times absolute slope added to the loss. The available-water model uses the two-parameter family and may get the mechanism wrong. Deterministic ties prefer lower slope, then lower rate.

Report equal-weight repeat means for each fixed regime and forcing split: trajectory MAE, peak error, any violated *observable* budget, and frequency of truth exceeding total observable supply at any step. Compare all five, no post-hoc variant or recalibration. Define the unit of replication as the synthetic repeat. Show wins/losses by repeat for the target-only contrasts, never confidence intervals for field performance. Distinguish built-in conservation of an incomplete budget from a scientific model of an open system. Publish all eight cells and failures.
