# Why averaging arrival forecasts changes a fair allocation

In [24 controlled fictional decision packets](UNCERTAINTY_PROTOCOL.md), optimizing the **expected minimum service** directly selected a different plan from optimizing the minimum under **mean arrival fractions** in 10 cases. Direct optimization improved the declared-distribution primary in six, tied it in 18 and never lost on the objective it optimizes. This is a comparison of estimands and decision rules, not a claim of improved field allocation. Both rules know the same modeled distribution, and neither knows the realized world.

| Rule | Mean of expected least-zone coverage, declared probabilities | Mean of worst-world coverage | Mean of expected delivered units |
| --- | ---: | ---: | ---: |
| Assume full arrivals | 13.05% | 11.72% | 4.260 |
| Plug in mean arrival fractions | 15.56% | 11.07% | 3.907 |
| Optimize expected least-zone coverage | 16.09% | 9.38% | 3.800 |
| Optimize worst-world least-zone coverage | 13.05% | 11.72% | 4.260 |
| Optimize under probability ambiguity | 15.08% | 11.72% | 3.990 |
| World-known oracle (unavailable) | 18.75% | 18.75% | 3.375 |

A concrete disagreement occurs with stock 5, one-quarter arrival in the delayed zone, and forecast probability 3/4 of zone 1 being delayed. Mean-arrival optimization sends (3, 2), while direct expected-minimum optimization sends (4, 1), increasing the declared-distribution primary by 1/64, or 1.5625 percentage points. Taking the minimum of two expected coverage values does not in general give the expected minimum. The oracle's lower total delivery is compatible with its higher minimum: it spends more stock on the delayed zone to distribute service more evenly.

The ambiguity rule maximizes the worse expected primary over the two probability endpoints of [1/2, 9/10]. Averaged across packets, that guarantee was 14.06%, compared with 13.44% for plug-in means and 12.81% for direct expected-minimum optimization. This is distinct from optimizing over the worst individual physical world. Under a reversed true probability of 1/10, outside the stated interval, the frozen ambiguity rule loses to the nominal comparator in all 24 comparisons (12.19% vs 15.94% mean primary). In-range optimization does not justify deployment under misspecification and does not establish reliable episode probabilities.

## Verification

The normative common scorer assessed all 288 policy-world rows (six rules per packet, two worlds per rule). None is infeasible because the synthetic design preserves stock, hard capacities and oversupply support for every candidate in both worlds. A separate verifier using only direct scalar formulas, independent plan enumeration and rational arithmetic rederived all plans and metrics, including objective-specific dominance and same plan in both worlds for the five non-oracle rules. The same physical scenario is reused at different probabilities; do not count these as independent disaster evidence.

Run from this directory using Python 3.12 with the standard library and the pinned common scorer and comparators:

```sh
set -o pipefail
sha256sum -c arrival-sha256s.txt
python -B arrival_study.py | cmp - arrival-ledger.csv
python -B verify_arrival_study.py | cmp - arrival-summary.json
```

For a later tabletop study, give both human and automated advice the identical declared uncertainty packet. Store realized arrival separately for evaluation, lock the objective before collecting data, and never use the oracle as the AI-only arm. The study does not depend on participant data, reserved FY2025 outcomes, historical FEMA values, or changes to frozen Track A.
