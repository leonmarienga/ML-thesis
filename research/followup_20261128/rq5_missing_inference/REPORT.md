# A positive observed contrast need not survive an exact missing-score test

**RQ5 methods rehearsal, no human data.** The linked [matched-pair design](../rq5_assignment_inference/REPORT.md) specifies the assignment unit; the [missing-score audit](../rq5_attrition/REPORT.md) gives descriptive bounds. This follow-up asks what an exact one-sided randomization test can conclude when the score is not known for every assigned pair.

## Test and completion rule

Assume independent fair assignment within pairs, stable unit membership and no interference. Both human arms have the same review opportunity. Each pair contributes one difference, d = session mean hybrid minus session mean unaided, not one difference per packet. The deterministic AI-only rollout is a separate descriptive benchmark; it does not enter the test. For a prespecified positive directional test of Fisher's **sharp no-effect** null, every joint sign flip is equally likely under the null in the complete data. Flipping subset S changes the observed sum by −2 times the sum of d over S. Thus the inclusive one-sided p-value is the fraction of subsets whose signed differences sum to zero or less.

Increasing any d cannot create a new subset satisfying that condition. So for pair bounds l and u, the smallest possible p-value is at u and the largest at l, provided both box corners are feasible. If additional cross-pair constraints prevent a corner, the outer range still holds. For the actual completion, the upper p-value is at least as large as its exact randomization p-value. Rejecting only if this upper value is at most the prespecified alpha is conservative under the sharp null and stated design, provided the approved bounds always include the actual complete scores. This argument does not require missingness to be random, does not validate a complete-pair selection rule, and is not a conditional test restricted to the observed missingness pattern. Numerical endpoints that are only probable do not meet the enclosure requirement.

| Fictional scenario | Pairs | Full-ledger mean difference | Exact one-sided p range | Reject for all compatible completions at .05? |
|---|---:|---:|---:|---|
| Complete | 6 | 11/40 | 1/64 | Yes |
| Sixth hybrid score missing; [0,1] | 6 | [17/120, 37/120] | [1/64, 1/8] | No |
| Certified lower bound 3/5 by stipulation | 6 | [29/120, 37/120] | 1/64 | Yes, only under that logical bound |
| Drop the incomplete pair, diagnostic only | 5 | 1/4 | 1/32 | Not an approved substitute |

Every compatible full-ledger difference stays positive when the sixth hybrid score is missing, but some completions cannot reject the sharp null. The complete-pair result would reject in this constructed example despite that ambiguity. Descriptive positivity is not randomization significance or a demonstration of human benefit. The certified bound is invented to test the verifier, not a suggested way to reconstruct withdrawals or use restricted records. Nothing here licenses a two-sided extension of the monotonicity proof, an average-effect CI, case exclusion, retrospective choice of direction, or an effect-size claim. A real study needs approval, an approved endpoint and missingness handling, frozen assignment/analysis plans, and a justified sample size and inference method.

## Reproduce

`python -B run.py FIXTURE.csv > /tmp/rq5-missing-results.csv` and `python -B verify.py /tmp/rq5-missing-results.csv` (standard library). The main calculation enumerates subsets; the verifier uses direct signed reassignment of the full sum, checks 144 declared-grid completions, 251 other vectors, four invalid arguments and exact aggregates. A mutated scenario is refused. Grid enumeration is a fixture cross-check; monotonicity establishes the continuous box result. No participant material, protected data or archive updates.
