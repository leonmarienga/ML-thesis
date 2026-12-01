# Exact zone-factorized comparator for fictional single dispatch

The [arm-neutral scoring contract](REPORT.md) now has a second exact comparator with a larger tractable domain. It tests complete-information optimization, not an independently operated AI arm, human behavior, or real relief effectiveness.

## Method

Enumerate valid integer options by zone using cargo, handling, stock-implied cell limits and no delivered oversupply. Compute the exact service ratio for the local options in positive-demand zones. The optimal global minimum must equal one such ratio; binary search those ratios because feasibility at a floor is monotone.

At each tested floor, sweep zones and retain states keyed by cumulative shipments per commodity. This key fixes stock remaining and handling used. At the highest feasible floor retain, per state, the prefix with greatest additive weighted delivery and, on a tie, the smallest row-major prefix. Prefixes with equal shipment totals by commodity have identical continuation feasibility and tied total shipment count. For an identical continuation the row-major prefix ordering remains the same. At the terminal states maximize weighted delivery, minimize units shipped, and finally use row-major order. Check the chosen plan with the original scorer; decisions use integer and rational arithmetic.

## Verification

- Exact scores and selected plans match the original exhaustive comparator in **66** fictional cases: six earlier fixtures and 60 locked-seed cases, with one to three commodities and zones. In the seeded subset, 18 have a positive primary and 39 have positive delivery; many are deliberately resource-constrained.
- An independently bounded three-commodity, eight-zone fixture has **42** available units and 12 of need per zone. A floor above **5/12** would require at least 48 integer deliveries. A separately constructed feasible plan delivers 5 in six zones and 6 in two, certifying floor **5/12** and secondary delivery **42**. This does not independently prove the large-case last tie-break; the small cases test it.
- The bigger fixture's prefilter Cartesian cell grid contains **59,604,644,775,390,625** vectors (not feasible plans). The prior exhaustive solver refuses it. Zone factorization considers 1,000 local vectors and 812,786 transitions; peak retained states are 2,331. These counts do not guarantee future runtime.
- Forced local-grid, transition, and state-limit failures returned no partial optimum.

Fresh-directory reproduction with Python 3.12 and no external dependencies: run python -B -m unittest -v test_dp.py, then compare python -B dp_replay.py output to [dp-receipt.json](dp-receipt.json). The scope is one dispatch, separable zone caps, and known arrival fractions. Future studies must keep the information given to participants and advice separate from realized arrivals visible only to the evaluator. No model was promoted, no fixed release or Track A changed, and no reserved outcomes or participants were accessed.
