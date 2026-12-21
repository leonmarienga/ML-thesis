# Sector partial pooling under fictional regime shifts

This extends the [fixed-envelope exercise](../sector_cost_envelope_stress/REPORT.md) with **trained synthetic estimators**, not actual procurement, government estimates, or FEMA obligations. With the same pseudo-random shocks for all policies, generate 100 fixed seeded replications of 24 synthetic episodes. Train on 12 whole episodes (4/2/1 observations per sector in each), then score on 12 separate episodes with four rotating held mission mixes. Unit rate is 1 plus sector effect, common uniform episode shock ±0.20 and independent uniform task error ±0.12. Held aggregate truth uses one rate per sector in a mission, multiplied by its quantity. Synthetic costs remain positive. The target is a toy aggregate resource cost, not a government financial label.

Train a flat mean, three separate sector means, and a fixed partial-pooling compromise that combines each sector's sample with eight pseudo-observations at the pooled training mean. The weight eight is a prespecified regularization choice, not an estimated Bayesian prior and not tuned on these outcomes. Three regimes use identical exogenous draws: no sector effects, stable effects (−0.15,+0.18,+0.02), and exactly reversed effects in the held period only. Stable and reversed regimes return identical fitted parameters in every replication; no test data are used for fitting.

| Fictional regime | Pooled mean MAE | Separate sector means MAE | Partial pooling MAE |
| --- | ---: | ---: | ---: |
| Homogeneous | 1.138510 | 1.144853 | 1.142143 |
| Stable sector differences | 1.343305 | 1.144853 | 1.166258 |
| Reversed sector differences | 1.326233 | 1.758270 | 1.642726 |

The best choice depends on whether sector contrasts are stable. In this design partial pooling loses to the best endpoint in each regime; it reduces, but does not remove, the shift penalty. Pooled beats both alternatives in 99 of 100 replications under reversal. These are constructed assumption stresses, not empirical superiority, prediction intervals, or a rule for switching models. The separate-sector estimator's errors are identical in the homogeneous and stable scenarios by location equivariance with the matched noise; checked 100/100 as a sanity test. `node replay.cjs` regenerates all 300 replication summaries (3,600 held episode predictions per policy across all scenarios), using isolated synthetic episodes. Seeds/regimes are not real or independent validation cohorts.

A future authentic comparison requires request-linked decision-time quantities, mutually comparable task units and matched clock/financial stage, with episode-purged chronological validation and shrinkage chosen entirely inside training. Holding a date range does not create independence if a shared procurement vehicle spans both periods. No real mission coverage was estimated, no recruitment, government contact, FY2025 access or release change.
