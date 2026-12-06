# Training-side stress screening limits some synthetic runoff-transfer losses

**Executed and independently verified; no model promoted.** A fixed low-fidelity physics offset helped nominal simulation in the [prior experiment](../runoff_transfer/REPORT.md) but degraded under distribution shift. This follow-up uses a new, disjoint set of invented storms and a combined hydrologic shift not supplied to the transfer-weight selectors. It tests whether two alternatives reduce the trade-off, not whether they estimate actual river peaks.

## Design

All methods receive the same six future synthetic rain bins and one antecedent wetness value by construction. All fitted regressions use identical nominal high-fidelity fit examples and the same unit ridge penalty on their non-intercept coefficients. The direct model does not use simulator output. The fixed residual uses the low-fidelity log-peak as offset. The learned-prior model instead estimates its coefficient with the other features. Each candidate blend uses an alpha on the five-level grid in the [protocol](PROTOCOL.md); zero reduces to direct ridge and one to the fixed offset. A separate 48-storm training-side set per seed selects alpha. The nominal selector uses one synthetic outcome per selection storm; the stress selector sees two additional simulated counterfactual outcomes (loss-only and routing-only) and minimizes their worst domain MAE including nominal. No selector observes joint-shift or final held labels. The held set contains 256 new shared forcings evaluated under four outcome regimes. The result is paired across the 12 independently drawn training seeds, not 12 independent held populations.

## Results

Numbers are median paired MAE differences (synthetic depth-equivalent units) versus direct ridge. Lower is better. W/T/L give wins, ties and losses over the 12 fits for the specified evaluation; the worst domain is each method's worst of the four, per seed.

| Fit cases | Method | Nominal Δ | Unseen joint Δ (W/T/L) | Worst-domain Δ (W/T/L) |
|---:|---|---:|---:|---:|
| 8 | Fixed offset and nominal blend | −0.60085 | +0.29130 (1/0/11) | +0.21617 (2/0/10) |
| 8 | Learned prior coefficient | −0.41791 | +0.13400 (4/0/8) | −0.01754 (7/0/5) |
| 8 | Stress-screened blend | −0.18046 | +0.00022 (2/4/6) | 0.00000 (3/4/5) |
| 32 | Fixed offset and nominal blend | −0.49982 | +0.04274 (4/0/8) | +0.04274 (4/0/8) |
| 32 | Learned prior coefficient | −0.44281 | +0.00480 (5/0/7) | +0.00480 (5/0/7) |
| 32 | Stress-screened blend | −0.08183 | 0.00000 (4/6/2) | 0.00000 (4/6/2) |

Nominal validation always picked alpha 1. Stress screening chose alpha 0 in 4/12 and 6/12 fits respectively and did not consistently beat direct ridge even with two extra training-side simulated outcome regimes. At n=8 its joint-shift maximum deterioration fell from +1.661 to +0.930 units relative to direct, but six fits still lost and nominal median improvement fell to about 30% of the fixed-offset gain. With 32 fit observations, the learned coefficient improved the equal-domain average for all 12 fits under the constructed equal weights, but worsened the joint shift in seven. That is a sensitivity result, not a universal dominance, safety guarantee or reason to select a new model.

## Independent verification and scope

[Per-seed ledger](per_seed.csv), [summary](SUMMARY.csv) and [selection counts](ALPHA.txt) preserve all negative cells and ties. The primary implementation uses the previous source-pinned loss/store model and a standard-library linear solver. The independent verifier reconstructs capacities and direct analytical impulse convolution, verifies mass balance and uses augmented SVD regression. It matches 576 held MAEs to within 5.1e-10 and verifies all alpha selections and fitted physics coefficients. Clean copies reproduced the deterministic ledger and verifier receipt.

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py ../runoff_transfer/study.py | cmp - per_seed.csv
python -B -I verify.py per_seed.csv | cmp - CHECK.txt
python -B -I -S summarize.py > summary-check.csv 2> alpha-check.txt
cmp summary-check.csv SUMMARY.csv
cmp alpha-check.txt ALPHA.txt
```

Verifier: Python 3.12, NumPy 2.3.5. The matched forcings and imposed disturbance laws are fictional; hydrologic domain prevalence, real forcing availability and observed forecast skill are unknown. No peak timing, historical funding outcome, user study or field delivery conclusion follows. Authentic next tests require locked actual episode and forcing vintages. Frozen Track A and all reserved FY2025 outcomes remain untouched.
