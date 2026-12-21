# Disaster request revisions: replay order versus useful allocation

**Fictional exact stress test.** A request may be updated or cancelled. This fixture asks whether a fresh decision after receiving a log depends on the order in which records are replayed. It is not an empirical claim about cancellation rates, actual ERP logs or a response agency.

One stable request A changes from 6 to 2 to explicitly cancelled (0). There is one exact repeat of revision 2 delivered after revision 3. Other stable requests B and C need 5 and 4 units, respectively. One stock of 8 divisible-by-unit packets is dispatched once after intake, A then B then C; no reuse or return in the horizon. The only difference is record handling: overwrite with last processed record, or use the largest valid revision known at the fixed cutoff. The reference need for the late-cutoff score is A:0, B:5, C:4. Useful units are capped at each site's need. Both rules ship eight units; only useful units count as service.

| Late-cutoff rule or outcome | A, B, C sent | Replays | Useful units |
| --- | --- | ---: | ---: |
| Version-aware | 0, 5, 3 | 24/24 | 8 |
| Last processed: cancellation last | 0, 5, 3 | 6/24 | 8 |
| Last processed: either copy of revision 2 last | 2, 5, 1 | 12/24 | 6 |
| Last processed: revision 1 last | 6, 2, 0 | 6/24 | 2 |

The 24 permutations are replay orders of the same records, not independent worlds or a forecast for message disorder. Independent arithmetic: each of four entries is last in 3! orders; the duplicated revision therefore receives twice the count. Equal weighting across this constructed grid gives 5.5 useful units for the last-processed policy versus 8 for the versioned one. At earlier cutoffs, the versioned rule correctly **does not** use a cancellation it has not received. At the fixture's inclusive receipt cutoffs 1, 4, 5 and 7 it assigns `[6,2,0]`, `[2,5,1]`, `[0,5,3]` and `[0,5,3]`. No departure had occurred before the late decision; a later record cannot undo supplies already dispatched. Use a separate execution ledger if modelling such recourse.

The fixture rejects inconsistent payloads claiming the same request and revision. In actual use, stable request identity, authority and issuance sequence would need provenance; an apparent higher number or apparent cancellation is not self-authenticating. A replay with missing versions or uncertain receipt needs an explicit missing-evidence rule. Keep the as-of request snapshot, chosen plan, departure, arrival and acceptance separate. A planning system should score useful receipt independently of total shipped.

Run `node research/synthetic/request_revision_order/fixture.mjs`. Calculation executed in hosted JavaScript and independently checked with permutation counts. No native Node, agency data, new funding estimate, field effectiveness, participant evidence, Track A or FY2025 read, or review release change.
