# RQ4: Expected fairness versus simultaneous service under a dispatch lottery

## Question and design
Can a policy look equitable across repeated decisions while often failing both zones in a single event? This deterministic replay fixes two zones, one kit required per zone, one dispatch window, and no more than two kits per realized plan. A or B is a reliable local plan for its named zone, with no usable delivery to the other zone. P and Q ship one kit to each zone through a plan-specific shared dependency: both arrive or neither arrives. Assumed probabilities of both arriving in regimes 1 and 2 are P=(0.90, 0.20), Q=(0.40, 0.80). The regime is not observed before dispatch. Mix the four feasible plans before knowing the regime; do not confuse the lottery with dividing physical kits. These are constructed rates for a mechanism check, not estimated access probabilities.

Primary score is the minimum, over the two regimes and two zones, of each zone's service probability. Also report the minimum probability of simultaneous service and maximum probability of no service, both across regimes. Compare unconstrained optimization with ceilings of 25% and zero for no service. These caps are illustrative, not elicited operational preferences. Pure-plan comparators use the same worlds, risks, and capacity.

## Results
| Maximum no-service allowance | A/B/P/Q weights, out of 184 | Worst zone service | Worst simultaneous service | Worst no service |
|---|---:|---:|---:|---:|
| None imposed | 0/0/67/117 | 58.15% | 58.15% | 41.85% |
| 25% | 37/37/40/70 | 54.89% | 34.78% | 25.00% |
| 0% | 92/92/0/0 | 50.00% | 0.00% | 0.00% |

Pure local plans have a worst-zone service probability of zero; pure P and Q yield 20% and 40%, respectively, with worst no-service probabilities 80% and 60%. The zero-risk lottery protects one zone per event but **never** serves both, despite equal 50% marginal coverage. The unconstrained lottery's higher marginal score accompanies over 40% no-service risk in its worst regime. Reporting either equity or no-service risk alone would conceal a key cost of the preferred policy.

## Verification and scope
Replay enumerates 1,072,445 mixtures on the 1/184 grid with integer probability mass. The independent certificate uses algebra: let t be the share on P and Q, and z the worst simultaneous-service probability. Mixing the two regime payoffs with weights 6/11 and 5/11 gives the same balanced-plan payoff 32/55 for either plan, so z ≤ (32/55)t. Worst no-service risk is t − z, hence under cap c, t ≤ min(1,55c/23); the worst zone score is at most (1−t)/2+z. Under unrestricted continuous weights the bound 32/55 is attained by P/Q = 4/11 and 7/11; the grid result is within one probability-mass unit of it. The other two grid solutions attain the continuous bounds exactly. This confirms optimality under the named assumptions, not desirable use of random dispatch.

Run `node replay.cjs > /tmp/lottery-results.json`; compare that file to RESULTS.json, then run `node verify.cjs` from this directory. Both were executed as ECMAScript in an isolated V8 runner; no Node process, historical cohort, human participants, or operational dispatch was used. Keep the three metrics separate in the prototype; only investigate real application if joint route outcomes, demand, and policy constraints can be established. Frozen Track A and the FY2025 embargo were not touched.
