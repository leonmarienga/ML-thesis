# Two serial stores can fit the outlet exactly and disagree after intervention

**Fictional exact experiment; not a real flood forecast or engineering evaluation.** The earlier [runoff transfer benchmark](../runoff_transfer/REPORT.md) tested out-of-domain prediction error. This study asks a different question: can an unperturbed outlet hydrograph identify *which* physical store has which release rate? For this model, no.

## Why the ambiguity persists

For each step with input r and previously stored masses x and y, the interior transfer is u = a(x+r), the outlet is q = b(y+u), and the retained masses are x+r−u and y+u−q. The release fractions are a and b. For positive r₀ and initially empty stores, q₀ = ab r₀, and q₁ = ab [r₁ + (2−a−b)r₀]. Thus exact outlet data identify the sum and product, or the unordered pair, not its order. The fixed-rate cascade convolves two geometric impulse kernels; convolution commutes, so longer outlet histories or another forcing sequence cannot resolve the order under this model. Changing only the first rate introduces a physical ordering distinction. The general identifiability framing is consistent with [Gross et al., 2019](https://doi.org/10.1137/18M1204826); the discrete equations and paired intervention below are this study's own construction.

## Controlled result

Twenty fixed fictional forcing sequences, nine ordered combinations (including three equal-rate controls), and five rules give 900 receipts. Every plain future outlet total is point-identified. After shifting only the first rate by 1/8 from step three onward, the following envelopes concern **future total outlet difference** versus no shift.

| Calibration rule | Multiple candidates | True change contained | Median width (depth units) |
|---|---:|---:|---:|
| Exact outlet only | 120/180 | 180/180 | 0.223 |
| Exact internal-storage anchor | 0/180 | 180/180 | 0 |
| Nearest anchor with ±1 perturbation | 0/180 | 145/180 | 0 |
| Nearest anchor with 2× gain error | 1/180 | 156/180 | 0 |
| Retain all candidates consistent with the known ±1 bound | 35/180 | 180/180 | 0 |

All 120 unequal-rate outlet-only cases have distinct post-change totals under the two orderings (maximum gap 2.628 depth units). The 60 equal-rate rows are deliberately included controls. An internal measurement helps in this design, but forcing a single closest solution hides ambiguity or selects the wrong system under the tested measurement errors. A known, correctly specified anchor bound preserves the truth by construction and reduces ambiguity here; it does not justify assuming a bound for an actual sensor. The 180 rows per rule reuse nine fixed parameter pairs and are not 180 field events or a probability sample. The exact outlet, fixed model family, complete synthetic forcing and inclusion of the true rates are strong assumptions. Do not infer effects of changing a real reservoir, causal policy efficacy, or a general benefit of additional sensors.

## Reproduction

The primary code is an exact mass-balance recurrence. Independent verification directly sums the probability-like survival factors of mass released from each rain bin and recomputes all 900 receipts, including every rational interval and candidate. Both forms check mass conservation at every step. The initial four-rule aggregate is preserved separately; the declared bounded-anchor addition did not change an earlier row.

```sh
sha256sum -c SHA256SUMS
python -B -I study.py | gzip -n | cmp - LEDGER.json.gz
python -B -I verify.py | cmp - CHECK.json
```

No external dependencies except Python 3.12 standard library and gzip for the CLI. There are no authentic observations, operational recommendations, monetary labels, FY2025 accesses or changes to the frozen benchmark or review archive.
