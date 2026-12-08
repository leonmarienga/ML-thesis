# Episode-level interval coverage assurance

**Planning sensitivity only.** No historical declared outcomes, funding labels or forecasts were opened. This is a complement to paired detection power, not a ranking of monetary estimators. Read DESIGN.md for the target, assumptions and planning grid. Unlike declaration-level inclusion, an episode succeeds only if every prespecified comparable declaration in it is covered. Neither measure substitutes for the other.

For a prescribed coverage floor p0 and n independent, identically distributed episodes, invert the exact one-sided binomial test as documented by [NIST](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm). With f non-covering episodes, reject p ≤ p0 when the Binomial(n, 1−p0) lower tail at f is at most alpha. At each n, calculate the highest f that can pass and the probability of landing in that passing set under a specified p1. Bonferroni sensitivity divides overall alpha 0.05 by the number of prespecified claims. It does not require independent comparisons but does not fix dependence between episodes within a comparison.

| One-sided checks | Minimum completed episodes with 0, 1, 2, 3 misses for p0 = 90% | First n with at least 80% power if true coverage is 95% | Last n below 80%, searching through 600 |
| --- | --- | ---: | ---: |
| One | 29, 46, 61, 76 | 179 | 202 |
| Two | 36, 54, 70, 85 | 231 | 254 |
| Three | 39, 58, 75, 91 | 252 | 275 |

Even flawless observed coverage in a small catastrophic cohort does not resolve this type of coverage assertion. An acquisition count conditional on zero misses is not a powered sample-size plan, and the first power crossing need not remain above 80%. All sample sizes are hypothetical; no quotas or new thresholds are imposed on the thesis. When testing actual forecasts, lock benchmarks, cycle and decision-time admission before accessing outcomes. Report chronology, dependency clusters, episode sizes, missing or unadjudicated outcomes, interval widths and abstentions. A prespecified analysis must say whether abstentions count as failures or are reported with a separate coverage conditional on delivering an interval plus the rate of abstention. Neither drop unresolved episodes after seeing evidence nor treat a 95% binomial bound as valid under arbitrary dependence or severe temporal drift. This audit does not establish the ability to acquire such a cohort.

Reproduce with `python -B audit.py | cmp - metrics.json` using only the standard library. Boundaries and tail calculations use integers/rationals; 543 checks matched a separate forward-probability implementation at selected boundaries and grid points. Frozen Track A, FY2025 embargo and the sealed supervisor-review archive are unchanged.
