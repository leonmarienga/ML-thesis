# Truck-to-boat handoff: a missed loading window can strand stock

**Fixed fictional allocation study.** Two destinations each need six packets; depot stock is eight. Destination A receives by direct road. Destination B needs a land movement to the transshipment point, handling, and a boat leg. A valid plan sends 2–6 packets to B and the balance to A, at most six to either. A plan is chosen before knowing whether the feeder truck will miss the first loading window. Each retained window permits one boat movement of at most three packets and has its own handling capacity. Only packets loaded in time reach B by the horizon; stock remaining at the transfer site is not useful delivery. Travel, synchronized receipts and crew records are not fitted.

The nominal policy maximizes the minimum destination service with two usable windows, then total service. The stress-aware policy maximizes the worst minimum across one or two usable windows, then worst total. Remaining ties use smaller B dispatch. Since both demands are six, minimizing inequity by maximizing the lower count is equivalent to maximizing the minimum fraction in this fixture.

| Handling per window | Nominal B dispatch | Stress-aware B dispatch | Total if first window lost (nominal / stress-aware) |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 2 | 7 / 7 |
| 2 | 4 | 2 | 6 / 8 |
| 3 | 4 | 3 | 7 / 8 |
| 4 | 4 | 3 | 7 / 8 |

At handling capacity two, both plans deliver eight when both windows are usable, but minimum service changes from 4/6 (nominal) to 2/6 (stress-aware). If the first window is lost, each policy delivers only two packets to B. The stress-aware plan delivers six to A rather than four, without claiming a B gain. At capacity four, the boat limit of three makes additional handling capacity ineffective relative to capacity three. These modeled outcomes depend on the synchronized-window assumption, the fixed total, both stated demands and no emergency redirection of stranded stock.

**Independent verification:** executable stepwise loading checked all 40 plan × capacity × window cells against the separate closed form: B receives the lesser of B's dispatch and the number of retained windows times the smaller of handling and boat capacities. A service + B service + stranded inventory equals eight in every cell. Table values follow enumeration and the fixed tie rule. Run `node research/synthetic/handoff_window_capacity/fixture.mjs`; execution in this batch used hosted JavaScript. No calibrated delays, real receiving efficiency, participant evidence, funding labels, FY2025 access, or change to the fixed package.
