# Does reserving aid for demand verification improve coverage?

**2026-12-03 · RQ4 simulation · no authentic demand or receipts.**

A fixed stock of 12 aid units is sent to three fictional zones. An immediate dispatch can serve anyone without loss; holding back two or four units allows a second allocation after a report, but only 100%, 75%, or 50% of each late unit arrives within the decision horizon. Treat the late volume as divisible once in delivery and the dispatch positions as indivisible. Each zone needs four or ten units. Nominal modeling makes A and B demands co-move, with C independent. In stress testing A and C co-move, B is independent, and all marginal demand distributions stay the same. The policy does not learn or refit in stress testing.

The exact two-stage policies optimize expected lowest-zone coverage first, then expected total served demand, with deterministic tie breaks. The same second-stage dispatch is used for worlds with the same signal. The accessible information modes are no signal and exact Zone A demand; full demand is a non-operational diagnostic. Its nominal full-information bound is not a bound under distribution shift. Two shifted full-signal combinations are unseen and use a prespecified fallback.

| Reserve units | Late yield | Nominal no signal | Nominal Zone A only | Nominal full-information bound | Shifted Zone A only | Met units, Zone A only (both laws) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | n/a | 55.00% | n/a | n/a | 55.00% (immediate) | 12.0 |
| 2 | 100% | 55.00% | 55.00% | 60.00% | 55.00% | 12.0 |
| 2 | 75% | 52.19% | 52.19% | 55.94% | 51.56% | 11.5 |
| 2 | 50% | 49.38% | 49.38% | 51.88% | 48.13% | 11.0 |
| 4 | 100% | 55.00% | 55.00% | 62.50% | 55.00% | 12.0 |
| 4 | 75% | 49.38% | 49.38% | 54.38% | 48.13% | 11.0 |
| 4 | 50% | 43.75% | 45.00% | 47.50% | 41.25% | 10.0 |

Cells other than the last column are expected values of each world's minimum coverage across all three zones. Ties in displayed percentages are exact in the results file for these cells. Totals are met units, not aggregate coverage rates. All shipped and received units are modeled or accounted for; no observed humanitarian effect.

Zone A verification improved on the *same four-unit, half-yield reserve* without information by 1.25 percentage points under the design law. That apparent value vanished when demand dependence changed. Even before shift, the informed reserve was 10 percentage points below immediate dispatch and served two fewer units. Across the six reserve/yield combinations, Zone A information was never better than immediate dispatch. The full-information design could improve on immediate dispatch under some conditions, so the negative result is not a theorem against reserving resources. No statement about other objectives, multiperiod scheduling, verification delay/accuracy in the field, or real demand dependence follows.

**Reproduction:** `python run.py > rerun.json; cmp results.json rerun.json; python verify.py` (Python 3.10+). The [locked protocol](protocol.md) specifies states, information, constraints, priorities and fallback. All 38 policy-law rows from 19 policies regenerated exactly and were independently rechecked with rational arithmetic, exhaustive feasible initial dispatch, independently enumerated second-stage cases and explicit off-support accounting. On first verification an integer division promoted capped coverage to floating point; the independent checker was fixed to represent both operands as rationals. No optimization results or tolerance changed. No seeds or external data. This study adds a benchmark for future decision-support trade-offs, not a promotion or update of the delivered manuscript.
