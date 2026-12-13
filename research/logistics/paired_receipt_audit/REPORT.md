# RQ4: A shared receipt cancels in the total, not necessarily in equity

**Result.** No single timely audit guarantees a strict ranking or exact tie across both possible reports, for either score under any of the three fictional supports. A shared receipt is algebraically irrelevant to total service differences but can rule out one direction on the least-served-zone score: under the X=Z stress case, a certified absence of C changes A−B from −4…+3 to 0…+1 crate for that score. This is weak dominance, not a strict win. The other C report leaves both signs possible.

## Locked design and measurement

[Protocol](PROTOCOL.md) was published before computation at `8a54affecf1c384028b4ee5d05bce17930482080`. Both policies dispatch 13 crates against 10-crate demand in each of two zones. Their matched total-score contrast is 6X + Y − 7Z, and the least-zone contrast is min(4C + 6X, 3Y) − min(4C + 2Y, 7Z). C is an identical four-crate shipment in both plans. All four states are binary on-time usable outcomes under the fictional transport mapping. A reported state only constrains results when received by the audit cutoff. Every endpoint is attained in the listed support; the ledger records discrete attained contrasts, not just envelopes.

| Support | Worlds | Paired total A−B | Separate marginal envelope | Paired least-zone A−B | Separate marginal envelope |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full binary cube | 16 | −7…+7 | −13…+13 | −4…+3 | −6…+3 |
| Coincident X=Z | 8 | −1…+1 | −13…+13 | −4…+3 | −6…+3 |
| Exclusive XZ=0 | 12 | −7…+7 | −13…+13 | −4…+3 | −6…+3 |

Under exclusive XZ=0, a timely X=1 report certifies that A wins on total by 6–7 crates; a timely Z=1 report certifies that B wins by 6–7. Separate marginal envelopes are [0,13] and [−13,0] in those two cases and cannot certify strict direction. A 0 report for either queried route cannot certify a strict direction. Under the full cube, Z=0 allows only A or tie on total and Z=1 allows only B or tie. No audited branch in any support establishes strict superiority or an exact tie for the least-zone score. The figure of zero in a bound means a tie is feasible, not that equality is known.

| Support and score | Width without audit | Largest remaining width by queried state: C / X / Y / Z | Timely audit branches with strict direction or exact tie |
| --- | ---: | --- | --- |
| Full cube, total | 14 | 14 / 8 / 13 / 7 | None |
| Full cube, least zone | 7 | 7 / 7 / 6 / 5 | None |
| Coincident, total | 2 | 2 / 1 / 1 / 1 | None |
| Coincident, least zone | 7 | 7 / 5 / 6 / 5 | None |
| Exclusive, total | 14 | 14 / 8 / 13 / 7 | X=1 and Z=1 (separate queries) |
| Exclusive, least zone | 7 | 7 / 7 / 6 / 4 | None |

## Reproduce and interpret

Run `python3 evaluate.py > check.json && cmp check.json RESULTS.json && node verify.cjs check.json` from this directory. Two Python runs matched byte-for-byte. A separate Node calculation starts from bit masks and closed-form zone scores and checked all 54 rows and 24 audit summaries. The Python run checks both receipt branches for every query at the cutoff and verifies that the same report one tick late restores the no-audit bounds; it rejects invalid identity/state/clock, conflicting reports and empty support.

The three supports are assumptions, not observations. Narrow ranges and strict claims depend on correctly matching the counterfactuals, on verified arrival evidence and on independently defensible coupling. An open road alone is not proof of usable receipt. This fixture neither estimates the probability of success nor establishes deployment, real dispatch or humanitarian effectiveness. No funding data, sealed outcomes, participants, or protected artifacts were used.
