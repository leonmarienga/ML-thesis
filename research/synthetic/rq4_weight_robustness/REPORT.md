# Policy-rank robustness when the synthetic case mix changes

**The fixed-plan efficiency advantage can reverse after a modeled delivery shock.** With the same 48 artificial cases, the efficiency plan's leading overall coverage margin over max-min was 0.687 percentage points under equal weights after the 25% yield shock. If each world's weight can be at most twice its original weight, the worst allowed margin is −0.008 points. Holding the original normal/delay/closure shares fixed keeps that margin positive (+0.118 points) at the same cap. This tests sensitivity to the composition of the simulator, not a change in the actual frequency or effect of disasters.

## Design

Same verified [source plans and case scores](https://github.com/leonmarienga/ML-thesis/blob/8b2028f3e5f1d68b4920405430fe4bfe89349edd/research/followup_20261128/rq4_arrival_yield/REPORT.md); the bundled input exactly matches that study's published replay manifest. No new demand, route, plan, or population. The [protocol](PROTOCOL.md) specifies paired gaps on overall, high-vulnerability and least-zone covered fractions, before and after the 25% loss in high-vulnerability zones. Each policy gets the same nonnegative case weights, summing to one. At cap c, a case can carry no more than c/48 of the total mass; at c=1 this forces uniform weighting. Within each allowed partition, place as much mass as possible on the smallest paired gaps for the lower bound, and reverse order for the upper bound. Swapping any excess mass from a larger gap to an unsaturated lower gap cannot increase the objective, which establishes the greedy solution. Independent linear programs verify the bounds and minimize the cap needed to permit a zero mean gap.

| Metric after shock; equal-weight leader vs runner-up | Uniform gap (pp) | Worst gap at 2× cap, free / fixed mix (pp) | Minimum cap allowing tie, free / fixed |
| --- | ---: | ---: | ---: |
| Overall: efficiency vs max-min | 0.687 | −0.008 / +0.118 | 1.979 / 2.612 |
| High-vulnerability: vulnerability priority vs efficiency | 19.528 | +11.894 / +12.628 | None / none |
| Least-zone: max-min vs efficiency | 11.769 | +4.579 / +6.789 | 5.057 / 10.616 |

The baseline overall lead was positive under every allowed weighting of these worlds; its smallest single-world margin was +0.034 points. The minimum cap for losing the max-min least-zone lead fell from 10.969 to 5.057 with the shock when regime shares could change, or from 17.209 to 10.616 with fixed shares. The high-vulnerability aggregate scales uniformly by construction under this shock, so stable rank is not experimental evidence of robustness to heterogeneous local delivery delays. “None” means no tie in this finite support, not a universal guarantee. Contrast bounds need not occur under the same weighting and are not a combined ranking, deployment rule, or confidence interval. No authenticated delivery observations, participant data or FEMA outcomes were used.

**Reproduce:** Python 3.12 standard library for `python bounds.py | cmp RESULTS.csv -`; for the independent check use NumPy 2.3.5, SciPy 1.17.0 and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_lp.py`. It confirmed 144 extrema and all 12 break-even cases. Next: only calibrate allowable regime mixtures from independent route and delivery records; do not infer them from these constructed weights.
