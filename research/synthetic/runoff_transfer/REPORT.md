# Synthetic runoff: a physics offset helps in-domain and reverses under shift

**Implemented, executed and separately score-checked. No field or funding model promoted.** The [locked protocol](PROTOCOL.md) uses invented storm sequences and two mass-conserving conceptual rainfall–runoff generators. The study tests whether a low-fidelity prior is helpful when high-fidelity training support is scarce. It does not test actual forecasting skill, gauge discharge, regional climate, independent real storms, FEMA amounts, or operational readiness.

The low-fidelity model subtracts a wetness-dependent loss from each of six hourly rain bins and routes the nonnegative excess through one linear store. The nominal high-fidelity model includes accumulating wetness effects and a hidden soil term and routes into parallel fast/slow stores. Six zero-rain hours follow each storm; residual storage is accounted for, not assumed to have drained. Each model uses the same complete supplied rain and same wetness input. In this experiment those are available by construction, not observed forecast inputs. The loss-shift and routing-shift conditions change one mechanism at a time. Held input scenarios are paired across domains; training only uses nominal high-fidelity outcomes.

The untransferred baseline is ridge regression on three rainfall/wetness features. The transfer variant adds the low-fidelity log-one-plus peak as a fixed offset and fits ridge to remaining error using the same features, penalty, and nominal training examples. Controls use the raw physical output or a fitted intercept in log-one-plus space. None are selected or recalibrated on held outcomes.

## Key results

All quantities are synthetic depth-equivalent peak MAE units. Each cell compares 12 independently seeded training draws of the displayed size on the **same 256 held storms**, with counterfactual target variants across the domains. Deltas are medians of paired residual-minus-direct MAE, not differences of column medians. Negative favors residual transfer.

| Training size | Nominal paired delta (wins/12) | Loss-shift delta (wins/12) | Routing-shift delta (wins/12) |
| ---: | ---: | ---: | ---: |
| 8 | −0.606 (12) | +0.449 (0) | +0.561 (0) |
| 32 | −0.542 (12) | +0.082 (5) | +0.102 (4) |
| 128 | −0.570 (12) | −0.062 (7) | −0.061 (7) |

At n=8 the nominal median residual MAE was 0.340 vs 0.932 for the direct ridge and 0.419 for the physics intercept-only control. The same residual method lost to direct ridge for all 12 seeds under both shifts. At n=128 in the 75 held wet scenarios, residual beat direct ridge in every seed in both shifts, **but** the intercept-only control had lower median MAE than residual in both (loss 1.235 vs 1.746; routing 1.497 vs 2.008). [Per-seed results](per_seed.csv) and [summary](summary.csv) report all declared regimes, including negative findings. Neither the training seeds nor the matched counterfactuals justify field-level confidence intervals. This is sensitivity to precisely defined modeling changes, not a universal effect of physics-informed learning.

## Replay and limitations

Use Python 3.12 and NumPy 2.3.5 for the independent replay only:

```sh
python -B -I study.py
python -B -I verify.py
sha256sum -c SHA256SUMS
```

The primary generator and linear solver use only the Python standard library. The separate verifier constructs a direct impulse convolution and augmented least-squares ridge fits, agrees on all 216 grouped results and 18 summaries to recorded precision, and independently checks the mass balance. Max primary mass-balance discrepancy is 2.13e−14 depth units. No actual hydrology dataset was opened. This work does not change the historical benchmark, access FY2025, or substitute synthetic peaks for monetary or humanitarian labels.

Follow-up gate: use a new chronology- and source-verified physical benchmark with independent storms and documented forcing availability before testing real transfer; compare against direct observations and a locked simpler calibration. Until then, retain this finding as a synthetic falsification of uniform transfer benefit.
