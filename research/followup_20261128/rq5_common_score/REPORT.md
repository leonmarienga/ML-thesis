# RQ5 shared single-dispatch scorer and exact microcase comparator

**Implemented and independently checked within fictional fixtures.** The earlier exploratory single-dispatch parity test was not an evaluator contract; the [fixed tabletop protocol](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/tabletop/PROTOCOL.md) is not edited. The new candidate is arm-neutral: any valid single-dispatch plan, whether proposed by a human, automation, or both, is checked by the same function. It does not assign arms, collect participant data, or run operational dispatch.

## Explicit choices

- The case provides a commodity-by-zone demand matrix and one integer stock per commodity, a cargo capacity per zone route, one handling budget, positive integer cargo/volume coefficients, positive prespecified standard-service weights and an integer arrival fraction in basis points per commodity and zone. The weight maps one delivered unit into a shared service-point scale. Weighted sums do not imply that physical units of different commodities are interchangeable. Choose and justify weights before scoring a real study.
- The plan declares integer **shipments**, not receipts. The checker subtracts no losses from shipment-side stock, route or handling costs. In-horizon service is the product of shipment and arrival fraction; delivered excess is infeasible, not clipped. Integer and rational arithmetic leave no negative numerical tolerance. An infeasible submitted plan receives primary 0 and reason codes, not a quietly corrected plan. Unsubmitted states (missing, timed out, withdrawn) have no score, and the scorer does not dictate what earlier records to retain after a withdrawal.
- The primary outcome is the minimum of weighted delivered divided by weighted demand over **all positive-demand zones**. Inaccessible positive-demand zones stay in the minimum; zones with zero demand do not. A bank case with no positive demand is rejected. The secondary reported total is weighted in-horizon delivery, not the primary benefit measure.
- The comparator ranks feasible microcase plans by maximum primary, then maximum weighted delivery, then minimum integer units shipped, then lexicographic row-major order. The second objective matters: in the hard-closure fixture all seven feasible plans have a primary of 0, yet the comparator delivers 3 weighted units to the reachable zone rather than choosing zero shipments. Under a single-objective minimum, both plans would tie. A blank or late study response is never substituted for either plan.

## Evidence and reproduction

Independent, explicit two-by-two constraint and rational score formulas matched 1,536 plans across six fictional cases. The exact comparator examines only plans within provable cell caps. Its feasible counts, optimal scores and chosen plans matched a wider enumeration independent of those caps. One separate tied microcase checks deterministic selection. The scorer's stdin JSON boundary was exercised in isolated Python, including rejected duplicate and nonfinite fields, wrong shape, invalid quantity, and unscored state. Inputs are not mutated. The bounded comparator refuses more than 50,000 candidates without reporting a partial optimum.

Use a clean directory with the files below, Python 3.12 and no dependencies outside the standard library:

```sh
python -B -m unittest -v test_score.py
set -o pipefail
python -B replay.py | cmp - examples.json
```

The candidate is not a qualified full-size solver, complete Django experiment, standalone AI policy under uncertainty, or human-effect estimate. A common main endpoint does not make unequal interface, elapsed time, or available information comparable. Remaining gates: signed study contract and case bank, same production entry point in every arm, larger optimizer/feasibility tests, no-advice comparator and session assignment, privacy/withdrawal handling, preregistration and institutional ethics determination. Frozen Track A and the FY2025 outcome embargo remain untouched.
