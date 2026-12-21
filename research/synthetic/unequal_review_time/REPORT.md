# Equal alert counts can hide unequal reviewer workloads

## Fictional evaluation
Eight distinct episodes have fixed nonuniform review times of 1–6 minutes, known before selection. Set hard service budgets of 8, 10 and 12 reviewer-minutes. One completed review identifies a positive if the episode is positive; partial credit, repeat reviews, deadlines, travel and correlated staff queues are not modeled. The objective is expected count of detected positives, summing the specified marginal event probabilities. This linear expectation does not require independent Bernoulli outcomes. All units and probabilities are designed, not estimated from FEMA or participant data.

Compare four policies: choose the top three risks without regard to time; scan by risk and skip if the next item will not fit; scan by probability per minute with the same skip rule; and optimize the nominal sum exactly subject to time. Every decision is made from the nominal risks and given review times, held fixed across the two worlds. The shifted probabilities change evaluation only, giving more relative weight to expensive episodes. They are not available to the policies.

| Policy at 10 minutes | Chosen episodes | Time | Expected detections: nominal | Expected detections: under shift |
| --- | --- | ---: | ---: | ---: |
| Top three by risk (infeasible) | E1, E2, E3 | 15 | 2.35 | 2.45 |
| Risk rank with time skip | E1, E3 | 10 | 1.55 | 1.59 |
| Risk per minute with time skip | E3, E2, E8 | 10 | 1.53 | 1.54 |
| Exact nominal optimization | E2, E4, E6 | 10 | 1.60 | 1.31 |

The apparent advantage of the count-only policy is infeasible at all three tested capacities. With the same 10-minute constraint the nominal optimizer gains 0.05 expected detections against the risk rank, but loses 0.28 under shift. The risk-per-minute heuristic is not always optimal. The exact policy ties rate ranking under the 12-minute nominal budget and loses to risk ranking under shift at all three budgets. No preferred queue rule or actual staffing requirement follows from one constructed roster.

## Reproduction and next evidence
[Replay](replay.cjs) enumerates 256 subsets and cross-checks the optimal nominal value against a separate integer dynamic-programming recurrence at each budget. Feasible subsets: 51, 82 and 119. Fixtures check the 10-minute nominal/shifted scores and infeasibility flag. Execute `node replay.cjs | cmp - ledger.json`; this revision ran the JavaScript in the hosted execution tool, not a second native CLI. Integer hundredths in the [ledger](ledger.json) avoid rounding ambiguity.

The historical thesis review exercise holds declaration alert count equal; it did not observe review time. Do not reinterpret it as staff-minute parity, conflate touching an episode with identifying its qualifying member, or tune the risk weights on that test set. A later separately approved evaluation could log time to completion and direct detection against a prespecified budget and compare the same cases and horizons, without changing the original benchmark or claiming real cost from these toy minutes. No field or participant data, FEMA outcomes, FY2025 access or release changes.
