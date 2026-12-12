# Multi-stop routing saves time on nominal roads but concentrates interruption risk

**RQ4, synthetic only.** Both trucks start at the same depot with eight crates total and a maximum manifest of four per truck. Service deadlines are zone-specific and the comparison measures completed useful delivery, not dispatched load or successful return. The [locked protocol](PROTOCOL.md) fixed the two route sets, objectives, three design scenarios and six held stress conditions. The flexible route set contains all direct plans; it does not get a different fleet, stock, demand or deadline.

| Fixed plan | Nominal A/B/C crates | Nominal minimum zone coverage | Nominal drive ticks | Held mean useful crates | Held mean minimum | Held C crates in each case |
|---|---|---:|---:|---:|---:|---:|
| Direct, nominal-service objective | 1 / 3 / 4 | 50% | 28 | 7.50 | 41.67% | 4 |
| Direct, robust on design set | 0 / 4 / 4 | 0% | 22 | 8.00 | 0% | 4 |
| Flexible, either objective | 2 / 3 / 3 | 75% | 23 | 7.00 | 50% | 3 |

Nominal-service direct schedules one crate to A, returns through D, and then delivers three to B; the other truck carries four to C. The flexible optimum instead sends one truck A→B and the other A→C after one crate each at A. With no road changes this raises minimum service by **25 percentage points** and cuts drive time by **five ticks** at the same eight useful crates, but sends one fewer crate to the designated high-vulnerability zone C. The flexible objectives choose the same plan, not two independent observations. The design scenarios have delays but no hard closures, so the robust label is relative to that declared design set.

| Held stress (fixed plan, no redispatch) | Direct nominal A/B/C | Direct design-robust A/B/C | Flexible A/B/C |
|---|---|---|---|
| AB closed from tick 4 | 1 / 3 / 4 | 0 / 4 / 4 | 2 / 0 / 3 |
| BC closed from tick 4 | 1 / 3 / 4 | 0 / 4 / 4 | 2 / 3 / 3 |
| AB and BC closed from tick 4 | 1 / 3 / 4 | 0 / 4 / 4 | 2 / 0 / 3 |
| Five extra ticks C→A | 1 / 3 / 4 | 0 / 4 / 4 | 2 / 3 / 3 |
| B→D closed from tick 6 | 1 / 3 / 4 | 0 / 4 / 4 | 2 / 3 / 3 |
| Five extra ticks D→B | 1 / 0 / 4 | 0 / 4 / 4 | 2 / 3 / 3 |

- A completed A service consumes the tick before departure toward B; the flexible plan reaches the AB closure exactly at its inclusive tick-4 boundary. It preserves the two A deliveries but loses B. The separate BC closure is inert for the chosen flexible schedule. Thus the joint closure matches AB-only for this plan; it is not evidence that correlated failures generally have no incremental cost.
- Direct nominal delivery to B is on time after the A→depot reload under the nominal timing assumptions. In the held D→B delay it is late and scores zero, and that truck returns after shift. The same delay leaves a dedicated departure to B within the deadline. Under B→D closure all selected plans lose one planned return yet retain the B service already completed. Neither this retained service nor the modeled absence of redispatch is a safety recommendation.
- Under all design scenarios the direct robust maximin guarantee is zero. Its second criterion rewards total useful delivery, so it selects a plan with no service to A. It has the greatest held mean total and the worst held minimum. The experiment supports reporting the objectives and denominators separately, and diagnosing a zero fairness guarantee, rather than promoting a universal routing policy.

Two independent implementations searched **95 direct and 617 flexible** nominal-feasible paired plans (16 and 43 single-truck itineraries including unused). They matched all four optima and all 36 plan-by-scenario ledgers, including individual truck leg clocks, useful quantities, interruptions, and late returns. Arithmetic averages weight the deliberately chosen six stresses equally; they are not field probabilities, confidence intervals, a route authority, or evidence of relief effectiveness. The result has no congestion, differing per-crate handling, vehicle recovery, live requests, or routing after interruption. No funding records, participant data, FY2025 outcomes, frozen Track A edits or release changes.

```sh
sha256sum -c SHA256SUMS
python3 -I -B experiment.py | cmp RESULTS.json -
node verify.mjs | cmp VERIFICATION.txt -
```
