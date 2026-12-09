# Shelf life, travel delays and fragile optimization ties

**RQ4, fictional single-dispatch experiment, 2026-12-09.** This tests lot-specific use at arrival, not the earlier cold-chain experiment about seeing which stock is usable before commitment. It does not estimate real expiry or food safety, stock availability, travel delays, fairness or delivery effectiveness. All quantities and times are invented.

[Design](DESIGN.md) compares five dispatch rules in 64 cells, including scarcity and a fixed longer-delay challenge that the rules cannot use. All units are the same commodity. Each policy selects which labeled units to ship to two zones; both zones demand two. A unit is accepted only if expiry is at least arrival time plus a fictional use margin. The max-min objective maximizes the smaller accepted quantity (equivalently coverage because both demands are two). In-sample risk objectives use the two assumed states only. The additional longer delay is a scenario stress, not an independent observation.

| Policy | Shipped units | Expected usable arrivals summed over cells | Sum of planned worst-zone arrivals | Usable arrivals under longer delay |
|---|---:|---:|---:|---:|
| Expiry first, far-zone priority | 240 | 153 | 14 | 112 |
| Expiry first, near-zone priority | 240 | 232 | 96 | 152 |
| Nominal total optimizer | 240 | 205 | 54 | 116 |
| Expected-usable optimizer | 240 | 232 | 96 | 138 |
| Worst-zone optimizer | 240 | 232 | 96 | 138 |

Every policy dispatched the same quantity. Distant-priority expiry-first and nominal optimization scored worse on usable arrivals, while the simple **near-first** priority tied both delay-aware optimizers during planning and lost less under the longer delay. The expected and worst-zone optimizers did not reveal a trade-off on these scenarios. The expected optimizer was strictly worse than near-first in **10/64** longer-delay cells and tied the others. Near-first itself fell below its modeled worst-zone protection in **54/64** longer-delay cells, versus **56/64** for the two delay-aware optimizers.

Example: expiry (2,3,4,6), no margin, far arrival 2 or 3 with stress at 5. The expected optimizer assigns the dated units 3 and 4 to the far zone and sends the longest-dated unit to the near zone. Near-first sends units 4 and 6 to the far zone. Both plans deliver four in each planning state; in the stress state they deliver two vs three. No rule uses advance knowledge of which state actually realizes; the tie reflects a weak planning objective under this stress.

## Why the simple rule is strong here

The near route accepts **every unit in the experiment** under every state, so giving it shorter-dated units cannot reduce their usability. For four units, giving the far zone the two longest can only improve far acceptance, and two near shipments meet its full demand. For three units, near-first gives near two and far the longest; if another plan delivers two to far, it can only deliver at most one to near. It cannot improve total arrivals in any state: if the longest lot fails at far then all far lots fail, and otherwise near-first already gives three. Nor can it improve the minimum accepted count, which is at most one with three units. In a model with non-nested destination requirements, that argument does not follow. The dominant simple control and the failure of the arbitrary canonical tie are worth preserving, rather than presenting the optimizer as a gain.

## Reproduction

`python -B study.py | gzip -n -9 | cmp - cells.jsonl.gz`; `node verify.cjs | cmp - summary.json`. Python finite enumeration and a separately written JavaScript base-3 enumeration agree on all 3,424 candidate plans across cells, 320 selected-policy scores/objectives, and 10,272 state-level dominance checks for near-first total and minimum service. Both artifacts reproduced byte-for-byte. For a nontrivial follow-up, use **non-nested** route and lot constraints (facility handling, capacity, heterogeneous admissibility or local delay) and fix the tie rule before a fresh stress test. No field policy recommendation or manuscript release is implied.
