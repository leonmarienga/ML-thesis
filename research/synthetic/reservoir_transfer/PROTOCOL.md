# RQ2 protocol: when does a synthetic linear-reservoir prior transfer?

**Frozen before first execution, 1 December 2026.** This is a controlled synthetic method test, not a test on authentic rivers, FEMA dollars, 2025 declarations or operational forecast quality. All episodes are invented. It tests whether a known mass-balance simulator can supply a useful coefficient prior and whether a small local training set can detect harmful transfer.

## Mechanism and interventions

Use a normalized rainfall-effective inflow pulse over 12 steps, an initial storage and a routing model. Linear truth releases a fixed fraction of available water each step. The misspecified nonlinear truth makes the release fraction increase with storage; both conserve water. Inflow and storage are assumed known in this controlled scenario. All rainfall inputs are supplied ex ante as scenario forcing, not actual future rain or claimed forecast vintages. Gross and effective precipitation are not interchangeable. Discharge is evaluated in dimensionless water units, not physical cfs.

Source pretraining uses 512 independently seeded episodes from a linear simulator with release fraction 0.35. Three separate target regimes use: same fraction 0.35, slow fraction 0.13, and nonlinear release with a varying fraction clipped to [0.08, 0.78]. Use the exact same forcing distribution in all splits, intentionally holding covariate generation constant to isolate simulator mechanism mismatch. Add independent zero-mean measurement noise (SD 0.10) to target training observations only; exact latent flow is retained for held evaluation. The same fitted pipelines use 4 or 16 labeled local training episodes. No temporal carryover across episodes or sharing of rainfall draws between source, training and test. Eight independently seeded repetitions use 64 held-out episodes per target regime and report all six cells.

## Models and outputs

- Zero-intercept ridge on hourly lagged inflows and initial storage features, trained only on target episodes, penalty 1.
- Source-only ridge with penalty 1, unchanged during target evaluation.
- Source-centered ridge with penalty 1 and 64 additional prior weight, against the very same target observations as target-only. Penalties refer to the unnormalized sum of hourly squared residuals, so fixed prior weight shrinks more with less local data.
- Adaptive switch between target-only and source-centered using leave-one-entire-episode-out train MAE, with ties favoring no transfer. Refit on local training episodes only.

Primary comparison: held-out per-episode whole-trajectory MAE against target-only, average over repeats as one value for each regime and train size. Secondary: absolute peak magnitude difference, peak-time index difference, mean peak cumulative release in excess of available water, and negative predicted outflow frequency. Prediction clipping is not permitted; record unphysical predictions instead of silently correcting them. The linear data generator must conserve exact mass to floating tolerance; source-centered predictors are not hard-constrained and may violate physical limits. Repeat-level variation is descriptive, not authentic-river uncertainty. No tuning after evaluation and no candidate promotion. Publish negative transfer, including whether the adaptive switch detects all harmful repetitions. Do not use this fixture to set operational thresholds.
