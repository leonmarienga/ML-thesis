# Three-zone lot routing with non-nested compatibility

**RQ4 follow-up, fictional and uncalibrated, 2026-12-09.** In the [two-zone predecessor](../shelf_life_routing/REPORT.md) the near zone could use every lot and the simple near-first control tied both optimizers. That dominance proof does not apply when several zones need distinct, sometimes overlapping lot properties. This follow-up changes the feasible assignments, the number of zones and the delay profiles, so it is a new stress design, not a one-factor causal test of compatibility.

[Design](DESIGN.md) predefines four lot-zone compatibility matrices, two scenario weighting laws and two held delays. Each zone needs one usable unit; each lot can be allocated once. Any assignment must be usable in the unchanged nominal state to qualify. For the three planning states, the maximum expected total is computed by exact enumeration. A second objective maximizes the minimum **total across states**, with expected total as tie-breaker. It is not an equity or worst-zone objective. A third rule holds expected total fixed and breaks ties by the smallest expiry-minus-required-arrival slack across dispatched lots and all planning states. Larger minimum slack is preferred. Neither held delay is used in any choice.

## Results

| Group and policy | Expected usable arrivals summed across cells | Sum of worst-state total usable | Usable arrivals over both held delays |
|---|---:|---:|---:|
| Complete compatibility (24), near-first | 52.50 | 34 | 46 |
| Complete compatibility, scarcity-first | 51.25 | 32 | 50 |
| Complete compatibility, expected optimizer | 65.50 | 60 | 78 |
| Complete compatibility, maximin total | 65.50 | 60 | 78 |
| Complete compatibility, expected with slack tie | 65.50 | 60 | 82 |
| Non-nested compatibility (72), near-first | 170.25 | 120 | 166 |
| Non-nested compatibility, scarcity-first | 170.25 | 120 | 166 |
| Non-nested compatibility, expected optimizer | 190.00 | 161 | 226 |
| Non-nested compatibility, maximin total | 190.00 | 162 | 227 |
| Non-nested compatibility, expected with slack tie | 190.00 | 161 | 240 |

Both greedy rules fell below the exact expected optimum in 44 of 72 non-nested cells, and also in 21 of 24 complete-compatibility cells. Thus the failure is not attributable to non-nestedness alone. In the three-zone complete-compatibility cells, feasible nominal lot choices and vulnerability to delays can still differ across destinations. The two greedy rules tie on summed non-nested scores and one does not rescue the other. The maximin rule slightly improves summed modeled worst-state receipts without sacrificing expected service in this grid; the study did not expose a strict conflict between those objectives. In the non-nested cells, all five methods sent 214 units summed across planning cells, so more usable stock under held delays is not an increase in dispatch.

The slack rule matched expected totals by construction. Across all cells it improved held usable receipts in 14 and tied in 82, with 18 additional receipts summed over the two held states (322 versus 304). This is a result for these held patterns, not a general robustness guarantee, and it does not certify receipt or fulfillment. In one cell, with masks (1,3,4,6), expiry (2,3,5,6), nominal travel (1,2,3) and margin 1, the generic expected rule selects lot indices (0,1,3) for the three zones; the slack-aware rule chooses (1,3,2). Both achieve the same planning totals (3,2,2), yet their held totals are (0,1) and (1,3), respectively. This reveals the decision effect of a tie rule even when the displayed expected score is identical.

## Replay and limits

`python -B study.py | gzip -n -9 | cmp - cells.jsonl.gz`; `node verify.cjs | cmp - summary.json`. Python constructs zone-to-lot maps; the JavaScript checker independently enumerates lot-to-zone assignments and rebuilds both greedy policies. All 2,292 feasible assignments in the 96 cells and 480 policy receipts were checked, with byte-identical repeat results. The 96 cells reuse base rosters and delays; do not treat them as an independent sample. No live route, real shelf-life data, operational advice, funding records or reserved FY2025 outcomes were used. Before field testing, define lot handling, use windows, constraints and dispatch records with independent evidence. Report per-zone outcomes and decision cost rather than promoting aggregate simulated receipts to an effectiveness claim.
