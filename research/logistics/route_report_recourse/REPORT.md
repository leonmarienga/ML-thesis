# RQ4: A road warning can help or hurt one truck's next routing decision

**Result.** Using the report's actual receipt clock recovered on-time service for B in two scenarios where always taking AB failed, but lost B in 13 scenarios where AB would have worked. This controlled counterexample does not support deploying the warning rule. The scenario frequencies are constructed, not observed probabilities.

## Design and exact outcomes
The [locked protocol](PROTOCOL.md) applies one conditional turn at A to the same two trucks and eight-crate manifests as the earlier nominal flexible plan. Truck 2's decisions are identical in every comparison. No changing quantities, waiting for news or selecting weights after seeing results. With the other five crates delivered, each successful B unloading contributes three crates and raises minimum coverage from zero to 75%. Late crates are recorded separately, not treated as timely aid. A prior unload stays credited if a later leg is interrupted.

| Rule | Scenarios with all eight crates on time (of 60) | Truck 1 interrupted | Truck 1 late return | Scenarios with late B unload | Total elapsed drive ticks over grid |
|---|---:|---:|---:|---:|---:|
| Always AB | 30 | 30 | 0 | 0 | 1,230 |
| Always via depot | 10 | 20 | 10 | 30 | 1,560 |
| CLOSED received by decision | 19 | 25 | 6 | 16 | 1,395 |
| CLOSED issued by decision (inadmissible diagnostic) | 18 | 24 | 6 | 18 | 1,428 |

Receipt trigger versus always AB: **2 wins / 45 ties / 13 losses** in three-crate on-time B service. Versus always detour: **12 / 45 / 3**. Versus the issue-clock diagnostic: **2 / 57 / 1**. All four are paired on the same 60 scenarios. An interrupted move contributes no driving ticks on the blocked segment, so totals cannot be treated as efficiency comparisons by themselves.

| AB condition | Comparator | Nominal detour | DB +1 tick | AD blocked |
|---|---|---:|---:|---:|
| Passable | Always AB | 10 | 10 | 10 |
| Passable | Always detour | 5 | 0 | 0 |
| Passable | Receipt trigger | 7 | 5 | 5 |
| Closed | Always AB | 0 | 0 | 0 |
| Closed | Always detour | 5 | 0 | 0 |
| Closed | Receipt trigger | 2 | 0 | 0 |

Each cell is the count delivering B on time among ten fixed conditions (two first-leg times × five report cases). The road truth and report status are crossed, not calibrated.

## Why the boundary matters
With no DA delay, receipt of a true CLOSED at tick 4 makes the detour meet B's deadline exactly (unload t14, truck returns t19). Its nominal driving total is 29 versus 23 ticks for the unobstructed AB route, which unloads B at t7. A single DB delay or a one-tick common DA delay moves detour unloading to t15. In the latter case, a report received at t5 has become usable but cannot restore the time margin. In an AB-passable scenario with AD blocked, a false CLOSED warning can replace a feasible direct delivery with no attempted DB leg. This is missed service, not an assertion of safety or unsafe dispatch. A CLOSED issued t3 and received t5 cannot be acted on at t4; substituting issue for receipt changes the route in six scenarios and B service in three, in both directions. The diagnostic's aggregate is therefore not a correction factor for unknown reporting delay.

## Verification and limits
In a clean directory with these files, run `sha256sum -c SHA256SUMS`, `python experiment.py | cmp RESULTS.json -`, and `node verify.mjs` (Python 3.10+, Node 18+; no packages). Python traverses each route; JavaScript derives clocks directly and reconciles every field of 240 ledger rows. A mutated late-visibility flag was rejected. No field outcomes, probability estimates, hazard routes, survey data or FEMA funding outcomes are used. Scientific scope is the specified finite grid; no retraining, clinical or operational guidance, and no changes to Track A, the FY2025 embargo, or the sealed review version.
