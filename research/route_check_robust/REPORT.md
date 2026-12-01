# Optional route checking under bounded reliability

**Synthetic decision analysis; no operational or participant evidence.** The earlier [one-check budget test](../route_confirmation_budget/REPORT.md) found that mandatory nominal targeting lost to no check when verification quality degraded. This follow-up asks whether check selection and an explicit decision not to check can prevent that loss under a stated reliability range and nonzero checking burden.

The local pre-score [protocol](PROTOCOL.md) was hash-locked before the first evaluation. All four approaches used the same 20 equally weighted fictional triples. The optional robust rule checked only the prior 0.72 profile (present in 10 triples); when it checked, it dispatched only after a positive signal. This behavior was constant across the three prescribed costs. It follows from the maximization over contingent rules and the quality-bound corners, not from choosing the best rule after seeing the test grid. The actual-quality scenarios were not inputs to the policy at evaluation.

## Example at check burden 0.05

Expected total loss per round, with check cost included (lower better):

| Reliability scenario | Never check | Mandatory nominal | Optional nominal | Optional robust |
|---|---:|---:|---:|---:|
| Sensitivity/specificity 0.90/0.90 | 1.0150 | 0.6586 | 0.6581 | 0.7580 |
| 0.65/0.65 | 1.0150 | 1.0976 | 1.0834 | 0.9530 |
| 0.93/0.65 | 1.0150 | 0.9234 | 0.9225 | 0.8522 |
| Checks per 20 rounds, all scenarios | 0 | 20 | 19 | 10 |

For correct priors, the robust policy did not increase expected loss in any modelled round at any tested pair of quality values and costs. Across the full quality grid, its average gain versus never checking ranged from 0.0820 to 0.3004 at cost 0.01, 0.0620 to 0.2804 at 0.05, and 0.0370 to 0.2554 at 0.10. The guarantee extends to the interior of the stated rectangle because expected gain is affine in sensitivity and specificity, with no check explicitly available at every round. It is a statement about expected loss conditional on the model, not about every realized dispatch or maximum field harm. Optional nominal targeting still lost under degraded reliability. Robust selection sacrificed some mean gain at nominal quality.

**Out-of-range negative result:** At symmetric quality 0.60 and cost 0.10 the robust arm lost by 0.002 on average and by 0.004 in checked rounds. For a route with known prior 0.72 and a symmetric-quality check of accuracy q, the conditional modeled net gain is 1.56q − 0.84 − cost. This explains failure at 0.60 with cost 0.10; the conditional quality break-even is 0.94/1.56 ≈ 0.603. The earlier downward prior shift at quality 0.90 did not reverse the result at these costs; one shift does not establish a robustness bound for priors.

## Verification and limits

Exact Fraction arithmetic in the scorer uses route marginals. The independent verifier uses eight joint truth vectors, integrates over both signal outcomes, and independently searches the response rules, including constant response rules. All 4,320 cost × regime × policy × round rows agreed on route choice, response, pre-cost and adjusted losses and paired gains. Two isolated scorer runs were byte-identical; a changed scored cell was rejected. These are exhaustive finite scenarios, not confidence intervals, observed frequencies, operational accuracy, or causal evidence. Real use would need credible prior and verification bounds, timing and receipt evidence, and a check burden agreed with operators. The model charges an abstract check cost, not measured time or crew cost. No field data, funding estimates, frozen Track A, or FY2025 outcomes were accessed or changed.

```bash
set -o pipefail
sha256sum -c SHA256SUMS
python -I -S score.py > /tmp/robust-route-ledger.json
gzip -dc ledger.json.gz | cmp - /tmp/robust-route-ledger.json
python -I -S verify.py /tmp/robust-route-ledger.json | gzip -n -9 | cmp - summary.json.gz
```
