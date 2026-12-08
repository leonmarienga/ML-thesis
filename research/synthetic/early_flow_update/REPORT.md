# Early-flow updating under routing and forcing errors

This fictional sensitivity replaces a wetness-to-routing association with an observed first-flow-bin update. The preceding [wetness-gated runoff test](https://github.com/leonmarienga/ML-thesis/blob/392cf36a1daa34808498ec8d14946c1245c0bdf1/research/synthetic/runoff_mechanism_mixture/REPORT.md) showed why a proxy can fail when the mechanism changes. Here a positive synthetic excess-runoff impulse enters two linear reservoirs, and the combined outflow plus remaining storage equals that impulse. Assume a single early measurement is available by cutoff; evaluate only the five future bins.

| World | Fixed half mixture | Direct clipped update | Half-step shrinkage |
|---|---:|---:|---:|
| Nominal | 0.923 | 0.197 | 0.486 |
| Upward-biased sensor | 0.923 | 0.793 | 0.680 |
| Shifted true release rates | 0.951 | 0.818 | 0.687 |
| Underestimated total forcing | 1.526 | 1.538 | 1.468 |

The table reports mean absolute future-bin error in fictional units for 216 matched factorial cases per domain. The half-step update passes the declared *shape-error* screen: it improves that metric in each designed world. The direct update is better nominally but fails when the total pulse is underestimated. Passing the shape screen does not imply volume reliability. Under the underestimated forcing, half-step future-volume MAE increases from 6.420 to 7.056; in the shifted-kernel world it increases from 1.643 to 2.514. Those are relevant failures if cumulative flow or accessible volume is the decision target.

The experiment does not validate a gauge proxy or a learned transfer model. For example, a first-bin observation of 12 units is consistent with either a pulse of 30 and fast fraction 0.50 or a pulse of 40 and fraction 0.25 using the nominal kernels. A first-bin reading alone cannot recover both forcing and routing. Further work requires separate forcing information, authenticated pre-cutoff gauges and independent episode tests. Preserve model error in both shape and volume when communicating uncertainty. No peak warning, monetary result or humanitarian outcome is inferred.

Replay with `python -B audit.py | cmp - metrics.json`. Pre-run design SHA-256: `cf24b5058caa8dec707f011b10fcbd46d29e1620a2246239b18b4e4067b790e1`. Direct kernel evaluation matched storage recurrence in 20,736 bin values to absolute tolerance 1e-11, with mass checks on each reconstructed curve. The four domains share the same factorial inputs; the 864 domain-case evaluations are not independent physical episodes. The frozen historical benchmark, FY2025 reservation and sealed review edition remain unchanged.
