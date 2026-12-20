# Deterministic comparator rehearsal for RQ5

The separate fictional case register now has a linked reference implementation and four **rehearsal-only** comparator plans. Its original AI slots remain placeholders; this is an explicit mapping to a new deterministic controller and toy payload, not a production model or a participant run.

| Case | Exact fair allocation | Priority-greedy allocation | Delivered each | Worst-zone coverage, fair vs greedy |
| --- | --- | --- | ---: | --- |
| A, reachable | 3/2/1 | 6/0/0 | 6 | 50% vs 0% |
| B, one closed route | 3/3/0 | 6/0/0 | 6 | 0% vs 0% |
| C, tight route cap | 1/2/2 | 1/4/0 | 5 | 20% vs 0% |
| D, near-full stock | 3/3/3 | 4/3/2 | 9 | 75% vs 66.7% |

The closed zone stays in the denominator. A zero minimum alone hides the redistribution among reachable zones. Equal total delivery does not mean equal vulnerability-weighted delivery (for example A delivers weighted units 14 vs 18). The rule explicitly chooses equality of coverage before the weighted objective; the fixture does not establish that these normative priorities are right for responders.

Reproduce with `python3 comparator.py | cmp - results.json` and `node verify.js results.json`. The standard Python exhaustive search and independently generated JavaScript stock-increment frontier agree over 196 feasible case-plans. Cases are designed, so no p value, field effect, human-only, hybrid, or comparative AI effectiveness is reported. One fixed comparator output per fresh fictional case; do not copy into participant rows or reuse for trajectories with persistent state. An approved, matched-information study, independently executed comparator with the approved controller, and ethics/supervisor clearance remain necessary. No FY2025 access or release changes.
