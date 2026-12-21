# Early minimum coverage versus final minimum coverage

## Locked fictional problem
Two zones each require four units by the end of round two. Both routes are open in round one and a four-unit first shipment must be dispatched; another four units are released in round two, not borrowable, and any of that second stock can remain unused. Before the first dispatch a model law assigns probabilities to four possible round-two access states. Second-stage access is fully observed before follow-up dispatch; there are no false reports, losses, or unmodeled transit delays in this fixture. No deadline on individual units other than the final horizon is inferred. The early minimum is a separate interim service constraint, not an assertion of authentic humanitarian urgency.

The first decision is `(x,4−x)` for integer x in [0,4]. Freeze the minimum first-round shipment to each zone at 0, 1, or 2. Select the same first decision in every realized state (nonanticipation). After the state is observed, maximize the minimum final served units, then total served. Over eligible first actions maximize expected final minimum, then expected total, then early minimum, then smaller left shipment. Four model laws are in [ledger.json](ledger.json); the asymmetric laws hold joint closure fixed at 10% and swap where single-route access lies.

## Result
Policy first optimized under left-only likely; then scored unchanged with the same second-stage rules under both laws:

| Early floor per zone | Dispatch left/right | Expected final min, planning law | Expected final min, reversed law | Worst final min |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 / 4 | 3.2 | 1.2 | 0 |
| 1 | 1 / 3 | 2.8 | 1.8 | 1 |
| 2 | 2 / 2 | 2.4 | 2.4 | 2 |

The two-unit interim floor gives up 0.8 units of expected final minimum under the planning law, but gains 1.2 if the access asymmetry reverses. With symmetric access or the symmetric law with more joint closures, equal split is optimal even without the floor. These are constructed tradeoffs, not evidence that a particular minimum is suitable in field use or that route openings are predictable.

## Verification and scope
Exhaustive integer enumeration evaluated 70 feasible second-stage allocation/state combinations over five first actions. Independently, filling every open zone's unmet demand is feasible (total residual equals four) and maximizes both minimum and total. Across both open, left only, right only, and neither, the minimum values must therefore be 4, 4−x, x and min(x,4−x); totals 8, 8−x, 4+x and 4. All 20 pairs matched. A first harness assertion had incorrect hand-entered expectations; the enumerated policy was not changed. Corrected checks freeze the independently computed candidate count and value totals. Reproduce with `node replay.cjs | cmp - ledger.json`. The generating JavaScript ran in the hosted tool; a separate native Node CLI invocation was not performed in this session. No authentic workloads, permissions, protected outcomes, or release changes.
