# Episode duplication can change the meaning of a nominal 90% interval

**RQ3 synthetic calibration design.** This supplements the earlier minimum-episode and audit-support calculations by changing the multiplicity of records within episodes, while the calibration and held episode laws are fixed. It does not retune the historical candidate, alter matched coverage comparisons, estimate FEMA errors, or open FY2025 outcomes. The [design](DESIGN.md) records the full comparison.

An episode has a routine or severe score, shared perfectly by all its records. Routine errors are uniform on [0,1], severe on [4,5], and calibration prevalence is 20%. The pooled controls pass repeated values to the same finite-sample rank formula; the episode control uses one maximum per episode. Because the scores within each episode are identical in this construction, covering the maximum covers all its records. The severe scenario is a latent label for evaluating coverage, not a predictor feature, with no class-specific calibration.

## Results for 19 independent calibration episodes

| Method | Matched equal-episode coverage | Held severe prevalence 40% | Severe-only coverage | Expected radius (arbitrary units) |
|---|---:|---:|---:|---:|
| One maximum per episode | 90.00% | 80.50% | 52.02% | 4.267 |
| Pooled, four routine records per episode | 76.05% | 58.40% | 5.48% | 1.481 |
| Pooled, four severe records per episode | 94.94% | 90.02% | 75.27% | 4.708 |

The matched 90% is a marginal result for a randomly drawn episode and repeated calibration draws, not a conditional severe-case guarantee. Doubling severe prevalence alone lowers it to 80.50%. The larger pooled severe radius happens to retain about 90% marginal coverage in that one shift, while still missing about one quarter of severe episodes. This does not recommend giving certain rows extra weight. With 49 episodes, the routine-duplicated procedure has about 76.13% matched coverage and 0.70% severe coverage; more independent samples under the same misweighted rule did not solve the target mismatch. At nine episodes the severe-duplicated rule and episode rule coincide in this design; do not describe duplication as inevitably changing the output.

## Mathematics and verification

Condition on the binomial count of severe episodes. For each type, its score order statistics map to a uniform interval. An integer ranked among pooled scores becomes the rounded-up quotient of its within-type rank and its record multiplier. Conditional coverage is linear in the relevant interval rank expectation; exact rational averaging gives the displayed results. A separate verifier uses a joint count distribution over the number of scores at or below a threshold and the number of severe episodes, then integrates its CDF using Gauss–Legendre quadrature. No order-statistic formula is shared. It agrees on all 27 rows to output rounding. Both methods were tested on a fresh copy, and an edited result was rejected.

Run `python -B -I -S exact.py | cmp RESULTS.csv -` and `python -B -I verify.py RESULTS.csv` (NumPy 2.3.5 for the latter). SHA-256 of results: `ebf11c04b1931be02d2a960a66a941488630fa46d38d0af72698c3fb5061fcb0`.

Coverage in a hierarchy requires specifying what is drawn and the unit that can reasonably be considered exchangeable. See [Dunn, Wasserman and Ramdas, *Distribution-Free Prediction Sets for Two-Layer Hierarchical Models*](https://doi.org/10.1080/01621459.2022.2060112) and [Barber et al., *Conformal Prediction Beyond Exchangeability*](https://arxiv.org/abs/2202.13415). Treat this study as a counterexample, not empirical evidence for a particular interval: true episode clustering, target dates, loss functions, verification and severe-case review budgets must be pinned before an independent prospective comparison. Report marginal and severe coverage alongside usable interval widths, with appropriate uncertainty and any observed shift.
