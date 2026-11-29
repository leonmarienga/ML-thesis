## Appendix G Conditional service loss after dispatch

### G.1 Purpose and design

This follow-up asks whether a fair allocation on paper remains fair when shipments to higher-vulnerability zones are less likely to arrive within the service horizon. It differs from Appendix F, where the dispatcher sees incomplete requests. Here all demand denominators, forecasts, stocks, route capacities and precommitted decisions stay fixed. The [archived implementation and replay](https://github.com/leonmarienga/ML-thesis/blob/8b2028f3e5f1d68b4920405430fe4bfe89349edd/research/followup_20261128/rq4_arrival_yield/REPORT.md) reconstruct two dispatch stages for three zero-floor policies in the same 48 synthetic worlds, with parity against 144 archived world-policy summaries. The evaluation multiplies the baseline arrival fractions for all five commodities in the three highest-vulnerability zones by 0.90 or 0.75. It does not reroute or reoptimize. Delayed units are unserved within the modeled horizon, not necessarily permanently lost.

### G.2 Results

**Table T17.** Mean least-served-zone coverage across 48 matched synthetic worlds. The 95% intervals summarize the paired, within-stratum world bootstrap, not uncertainty about real deliveries. Shock levels are relative changes in arrival yield; the final column reports percentage points.

| 0% floor policy | Baseline least-zone | 10% yield loss | 25% yield loss | 25% change (pp), with descriptive interval |
| --- | ---: | ---: | ---: | ---: |
| Efficiency | 22.89% | 21.51% | 19.03% | -3.85 [-5.58, -2.42] |
| Vulnerability priority | 8.15% | 8.13% | 7.62% | -0.54 [-1.34, 0.00] |
| Max-min | 40.30% | 36.57% | 30.80% | -9.50 [-11.20, -7.88] |

At the 25% loss setting the identity of the least-served zone set changed in 23/48 max-min worlds. The absolute decrease was 15.71 points in normal worlds, 9.84 in delay worlds, and 2.88 in closure worlds. On average the three policies retained their order for total, high-vulnerability and least-zone coverage, both pooled and within each transport regime. A separate exploratory within-world comparison found strict pairwise reversals in 15/48 worlds for total coverage and 6/48 worlds for least-zone coverage, despite the unchanged rankings of means. This is not additional independent replication.

### G.3 Interpretation and limits

Uniform proportional loss in the selected zones necessarily scales that subgroup's aggregate coverage by the same factor. The new diagnostic is how the minimum and its location change across otherwise fixed plans. A small fall in closure worlds does not demonstrate resilience, because already-low or zero service leaves little to lose. Without time-stamped arrival data, neither the magnitude of the shock nor its concentration is established for a real relief system. The experiment estimates no adaptive benefit, need outside the simulator, or real effectiveness. This result does not change the historical funding benchmark or support a human-participant claim.
