# One receiving dock: holding capacity can help or harm

**Status:** implemented, tested and independently reproduced on fictional cases only. This isolates a receiving-site bottleneck downstream of available stock, dispatch, and transit. It is not an estimate of warehouse processing time or humanitarian effectiveness.

[Protocol](PROTOCOL.md) fixes a one-dock, nonpreemptive case with identical consignments for all policies. Crisis deliveries may be counted at dispatch, arrival, unloading or final receipt; this experiment scores only unloading by a deadline. It does not model final handover to households. All 48 worlds retain V's service requirement, even in the three no-shows.

| Rule | Priority V on time / 48 | All three on time / 48 | Bulk A on time / 48 | Routine B on time / 48 | Total useful units | Idle ticks while bulk could start |
|---|---:|---:|---:|---:|---:|---:|
| First come, first served | 22 | 0 | 48 | 0 | 188 | 0 |
| Shortest-ready / earliest deadline / hold to 1 | 19 | 19 | 48 | 48 | 278 | 0 |
| Hold to 2 | 20 | 20 | 48 | 48 | 280 | 39 |
| Hold to 3 | 23 | 22 | 47 | 48 | 283 | 69 |
| Hold to 4 | 26 | 24 | 46 | 48 | 286 | 90 |
| Clairvoyant V-first bound (not implementable) | 27 | 26 | 48 | 47 | 292 | 9 |

Reservation to tick 4 yields seven more priority loads net and eight more units than earliest deadline on this grid, but it loses units in three paired cases. With V due at 6 and arriving at 5 for one tick, earliest deadline finishes bulk at 4 and accommodates V. The reservation has expired at 4, so bulk runs to 7 and blocks V. In two other loss cells the reserved policy serves V but loses bulk because its remaining time is insufficient. At no-show probability 1/2, equal weighting within each stratum yields +7/90 priority success and +4/45 units per world relative to earliest deadline; at all no-shows both methods serve the same units but hold to 4 still incurs three waiting ticks per world. Thus no rule dominates by service, bulk coverage and dock use together. These designed scenarios do not identify a real arrival law, optimal reservation time or burden of idling. Do not use the clairvoyant comparison as an implementable baseline.

**Reproduce:** from this directory run `python3 replay.py > replayed.json; cmp ledger.json replayed.json; node check.cjs`. The standard-library Python runner enumerates job orders for the clairvoyant bound and advances between online service decisions. The JS checker uses feasible time-grid search and per-tick replay with exact rational reweighting. It checked 48 worlds × 8 policies = 384 cells, 1,642 feasible time-indexed schedules, 1,743 unique observable online prefixes and 105 reweighted contrasts. Reservation policies are predetermined; results and clocks do not read any protected data. A useful next step would require measured arrival, queue, service and receipt clocks before calibrating this mechanism, separately from choosing a scenario stress grid.
