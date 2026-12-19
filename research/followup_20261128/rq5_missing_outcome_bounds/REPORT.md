# RQ5: missing outcomes can reverse an apparent advice benefit

**Fictional sensitivity check only; zero participants.** The [existing shared scorer](../rq5_common_score/REPORT.md) gives a submitted infeasible plan a recorded zero, and leaves missing, timed-out, and withdrawn responses unscored. This supplement tests how to report unscored outcomes in a future approved comparison. It does not change the scorer, frozen study protocol, software deployment or participant access. Use it only for a parallel human-only second-look versus human–AI second-look arm with the same timing, cases and opportunity to revise. AI-only remains a policy comparator, not an assigned person.

| Fictional arm | Assigned | Scored | Unscored | Mean among scored |
| --- | ---: | ---: | ---: | ---: |
| Human-only | 24 | 20, including 4 infeasible zeros | 4 | 48% |
| Human–AI | 24 | 16 | 8 | 75% |

## Bounds, not imputations

For a bounded score from 0 to 100, the mean over the full assigned arm, if that outcome is meaningfully defined for every assigned unit, lies between S/n and (S+100m)/n, where S is the sum of recorded scores, n is the assigned count, and m is the unscored count. The contrast ranges from the hybrid lower minus human upper to the hybrid upper minus human lower. Extremes are attainable with those bounds alone, not estimated values. With compliant recruitment and measures the assignment contrast would address assignment to advice rather than actual use. These are identification bounds in a fixed fictional sample, not confidence intervals, adjustment for population selection, or evidence for a mechanism.

The complete-case contrast is **+27 percentage points**, but the bounded full-denominator contrast is **−6.67 to +43.33 points**. If unscored human-only units would average 60% and hybrid units zero, the contrast would be zero. Those values are sensitivity coordinates, not claimed outcomes. Verify the endpoints directly from `(1200 − 960 − 4×100)/24` and `(1200 + 8×100 − 960)/24`. A second method convolves discrete missing totals on a 25-point grid, representing 5^12 assignments without expanding them. It gives the same extremes. Grid configurations are not equiprobable evidence and their counts are not a probability of benefit.

## What to lock before a study

- Define whether the question is plan quality conditional on submission, quality for every assigned decision under a meaningful hypothetical completion, or operational success under a deadline (separate observed endpoint). A deadline-success metric can explicitly penalize a failure to submit if justified and approved, but must not overwrite the unscored plan-quality field.
- Report randomized/admitted, eligible, scored, timeout, missing, withdrawn, and submitted-infeasible counts separately by arm. Do not assume withdrawal records can be retained; follow approved consent and minimization. If aggregate denominators cannot legally be retained, mark the estimand unsupported rather than reconstructing them.
- Predefine participant/case weighting and the level of randomization before extending these simple arm bounds. Repeated plans within one person are not independent. No stopping threshold, sample-size recommendation or analysis of human effects follows from this fixture.

Reproduce with `node bounds.mjs | cmp - fixture.json`. No link to funding targets or to any FY2025 outcome.
