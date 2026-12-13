# Pair the unknown outcomes when comparing interval coverage

On eight fictional episodes with some exact outcomes and some incomplete verification, the candidate-minus-baseline coverage difference is **between −25 and +50 percentage points**. Subtracting separate marginal extrema gives **−62.5 to +75 points**. The paired calculation is sharper because both forecasts must face the same outcome for each declaration. It still does **not** determine which method has higher coverage. These are finite-roster logical bounds, not confidence intervals or evidence of model improvement.

## What the test measured

The [locked protocol](https://github.com/leonmarienga/ML-thesis/blob/c1704e5a76e1ada3334ca8123a901722456c23d3/research/synthetic/paired_episode_interval_bounds/PROTOCOL.md) defines success as covering **every** declaration in an episode with its fixed closed interval. One episode contributes one point regardless of the number of declarations. For each uncertain outcome, allow only restrictions that would be certified for the same target and vintage; a fictional unofficial overlap hint is deliberately ignored. Results assume all combinations of the admitted rowwise supports are feasible. That is a restriction on feasible outcomes, not an assumption of statistical independence.

| Episode | Attainable candidate-minus-baseline coverage indicator | Why |
| --- | --- | --- |
| A | +1 | One method alone covers a verified value. |
| B and H | 0 each | With identical intervals, the unknown absolute coverage does not make the difference unknown. |
| C | −1 or 0 | The candidate interval is nested inside the baseline. |
| D | 0 or +1 | Baseline coverage implies candidate coverage; subtraction of separate margins wrongly allows −1. |
| E | −1, 0, or +1 | A crossed pair and an unauthenticated range leave both signs possible. |
| F | 0 | Both intervals cover the exact shared endpoint. |
| G | −1, 0, or +1 | Both can fail; either can succeed, but they cannot both cover this episode. |

The attainable cohort differences are the seven numerators −2, −1, 0, 1, 2, 3 and 4 divided by eight. The extrema can each occur under some feasible outcomes, but hypothetical extrema for the two methods need not occur together. The method does not claim every fraction or real value between the displayed endpoints is attainable. It differs from the existing [paired amount-error bounds](https://github.com/leonmarienga/ML-thesis/blob/7a7badf0cf321d068fb7443028f80e10b16d6587/research/funding_rl/paired_verification_bounds/PROTOCOL.md) and [sample-size audit](https://github.com/leonmarienga/ML-thesis/blob/7a7badf0cf321d068fb7443028f80e10b16d6587/research/synthetic/episode_coverage_assurance/REPORT.md); it is about verified support for shared interval-inclusion outcomes on a fixed roster.

## Exact algorithm and verification

Intersect each row's allowed values with the baseline interval or complement and the candidate interval or complement. Keep all feasible binary pairs. Combine them with componentwise AND within an episode, preserving the four paired states instead of separately summarizing each method. The score contributions are candidate minus baseline. Across episodes, take the sum support for those contributions. Each retained state has a feasible witness under the stipulated Cartesian product, so the finite-roster extrema are attainable. If a reliable cross-declaration constraint limits which values can co-occur, this routine cannot incorporate it; a jointly constrained solver would be required.

```sh
sha256sum -c SHA256SUMS
python -I -B -S audit.py CASES.json | cmp RESULTS.json -
python -B -S verify.py CASES.json RESULTS.json | cmp CHECK.txt -
```

A separate exact verifier enumerated boundaries, interval interiors and tails for the 12 declarations and 4,096 generated two-row episodes, checked all attainable roster numerators, method-swap symmetry and five malformed inputs, and rejected an altered result. This is a reproducible numerical and logical fixture only. It imposes no real roster, thresholds, calibration guarantee, funding model promotion or historical re-score. Frozen Track A, the delivered review package and all 143 FY2025 outcomes are unchanged.
