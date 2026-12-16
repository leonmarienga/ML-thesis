# Public evidence for a receiving bottleneck: calibration withheld

**Status:** primary documentary evidence admitted for mechanism context only; no public shipment-level observations admitted. Separate fictional sensitivity implemented and independently checked. This audit follows the [one-dock reservation experiment](../../synthetic/shared_dock_reservation/REPORT.md). Its purpose is to assess whether the queue and service clocks needed for field evaluation exist in these sources, not to fit or promote that experiment's policy.

| Primary source | Admissible evidence | Not established |
|---|---|---|
| [DHS OIG-05-36, September 2005, printed p. 22](https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_05-36_Sep05.pdf#page=28) | Retrospective account of a Florida-hurricane staging site: 600–800 vehicles in 24–36 hours, five staff available to receive supplies, drivers waiting hours for unloading and processing. Strong mechanism motivation distinct from a route-closure loss. | No named shipment/facility key in this passage, event logs, active bays, staff allocation, service times, measured queue distribution or household receipt. Nearby reporting on an improvised mission-assignment spreadsheet describes expected receipts, not a supplied unload dataset. |
| [DHS OIG-20-76, printed pp. 11–14](https://www.oig.dhs.gov/sites/default/files/assets/2020-09/OIG-20-76-Sep20.pdf#page=17) | Puerto Rico case: GPS geofencing within 5 miles of designated coordinates could create an arrival timestamp; reported within-island GPS coverage 3.4%; some entries were added manually well after movement. The 90-row audit sample covered two transport legs, 45 shipments each. No supporting documentation was furnished for 86 of those shipments; the four exceptions were packing slips from the second leg. | Geofencing is not a gate-in or dock start; an ingested date is not a contemporaneous clock. The 86/90 finding is an audit-documentation result, not physical no-shows, a measured delivery failure rate or a sample of household receipts. Packing slips are not signed destination receipts or dock clocks. |
| [Logistics Cluster, Goods Flow Management](https://log.logcluster.org/en/goods-flow-management); [Warehousing Documentation](https://log.logcluster.org/en/warehousing-documentation) | Operational guidance distinguishes scheduling offload, physical count/check and required documentation. A goods received note can be prepared before arrival or cover multiple consignments. | Neither an appointment nor a form creation date proves realized arrival, unload completion or final receipt. Guidance is not an observed event dataset. |

These sites and sources are not pooled. The audit did not obtain original gate logs, dock rosters, signed individual receipts or timely system snapshots. Absence here does not establish that such records do not exist. Reopening requires lawful access to a fixed expected-load roster plus linked shipment/leg identifiers, scheduled window, actual gate-in and unload start/end with their clock definitions, signed/internal custody events, partial quantities and exceptions. Keep source timing and decision-maker availability separate. A no-show label additionally requires complete observation through the defined window, retaining cancellations and exceptions rather than converting missing scans into zeros. A causal policy comparison would also need assignment/selection evidence and separation by incident; neither queue logs nor the examples below alone supplies it.

## Reproducible limits of the aggregate

The [protocol](PROTOCOL.md) constructs three FIFO witnesses sharing the same 600 arrivals over 24 hours and the same staff headcount. In these **fictional, non-calibrated** cases, active bays and service minutes are deliberately varied. Even the exact same arrival vector is more information than the Florida report provides. The calculated waits are illustrative, not bounds on real waiting times.

| Active bays × minutes per service | Median wait (min) | P95 wait (min) | Wait >120 min / 600 | Wait >360 min / 600 |
|---|---:|---:|---:|---:|
| 5 × 5 | 265 | 505 | 474 | 174 |
| 1 × 5 | 1,465 | 2,780 | 575 | 527 |
| 5 × 20 | 1,160 | 2,200 | 565 | 505 |

The nearest-rank wait median here uses rank 300 (not the arithmetic average of ranks 300 and 301). The same five staff and same hypothetical arrivals therefore allow over fivefold disparity in the modeled 95th percentile when only effective bays change; the public aggregate cannot choose among these mechanisms. Frequencies are not inferred real rates and this does not rerank the reservation policies.

Reproduce: `python3 replay.py > replayed.json && cmp results.json replayed.json && node check.cjs`. Python uses an event heap; Node advances minute by minute and verified three 600-row ledger digests and 21 numeric results. No FY2025 material, field model, participants, or manuscript-package change.
