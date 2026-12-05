# Route separation versus failure separation (RQ4)

**Question.** Can a geographically separate detour cut the probability that nobody receives aid, without improving average or complete service? Could that conclusion reverse if an event makes both the primary bridge and the detour unreliable at the same time?

**Fictional dispatch.** Two units, one per zone, no diversion after departure; success means that zone's unit arrives within a fixed horizon. In the shared plan both units traverse one bridge and then separate feeder routes. In the detour plan only the high-priority zone uses a separate route; the other still uses the bridge and its feeder. Let the bridge's open probability be b, feeder probabilities conditional on bridge success be a and c, and the detour's marginal success be d. Feeders are independent of each other and of the detour conditional on bridge state in this specified model. Hold d fixed while moving its success probability conditional on bridge closure between its feasible endpoints, with statistical independence in the center as a reference (not necessarily the midpoint of the range). There is no inferred distribution over these dependence choices.

**Result.** With b = a = c = 0.90 and d = 0.75:

| Plan / detour dependence | Neither served | Both served | Expected zones served |
|---|---:|---:|---:|
| Shared bridge | 10.90% | 72.90% | 1.62 |
| Detour least reliable during closure | 11.50% | 67.50% | 1.56 |
| Detour independent of bridge | 4.75% | 60.75% | 1.56 |
| Detour most reliable during closure | 2.50% | 58.50% | 1.56 |

The detour leaves average service unchanged across dependence cases, but mitigates or worsens total failure depending on its state when the bridge is closed. Under independence it reduces total failure while also reducing full success and expected service; no dominance follows. For loss equal to expected unserved zones plus a penalty times the probability neither is served, the independent detour becomes preferable only above a penalty of 40/41 extra unserved-zone equivalents in this one scenario (not a recommended weight). The high-zone marginal falls from 81% to 75%, so a decision policy prioritizing that zone's marginal must see this tradeoff rather than an unconditional resilience claim.

Across the 36 fixed parameter combinations, the detour reduced total failure in 35 under independence, in all 36 at its high conditional success during closure, but in only 28 at its low conditional success. The counts describe a deliberately constructed grid; they are not empirical frequencies. Even a separate path may share a flood/weather failure mode, so disjoint geometry does not authenticate independent accessibility.

**Reproduction.** `python -B -I -S experiment.py | cmp RESULTS.csv -` enumerates four binary outcomes with exact rational arithmetic for each plan. `python -B -I -S verify.py | cmp CHECK.txt -` independently checks all 216 rows with closed forms: P(both) = bac (shared) or b times P(detour succeeds | open) times c (detour), and P(neither) follows by inclusion–exclusion. No fitted transport capacities, travel times, operational probabilities, humanitarian effects or historical outcomes. The logical next input is joint incident-timed closure/access evidence spanning primary and detour routes for the relevant vehicles, not radar inundation alone.
