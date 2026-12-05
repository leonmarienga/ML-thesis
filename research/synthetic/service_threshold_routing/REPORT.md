# RQ4: Service thresholds under uncertain joint route availability

**Fictional scenario, no field data.** This exercise tests whether aggregate cargo arrivals can distinguish dispatches with different probabilities of serving both zones. Unlike the earlier inventory prepositioning experiment, stock locations and total exposure on each route are fixed here; only each crate's recipient changes.

## Fixed model
Four indivisible crates are committed in advance: two for each zone, with two slots on each of two routes serving both zones. All cargo on a route either arrives in the horizon or does not. No redirection, retries, partial transit, interaction between shipments, or post-dispatch knowledge enters the decision. If x is the number of zone 1 crates on route A, the feasible plans are x = 0, 1, 2; x = 1 balances both routes across both zones. Recipient tags are fixed, and the two-crate horizon target is the basis of aggregate unmet volume for all comparisons.

For route-success probabilities p and q and joint success j, the four outcome masses are 1−p−q+j, p−j, q−j, and j. Nonnegative masses are necessary and sufficient, so j lies in [max(0,p+q−1), min(p,q)]. Each reported service probability is affine in j; endpoint bounds are sharp over the entire continuous interval, not only the replay grid. Both routes can fail together under some admissible laws. Independence is neither imposed nor inferred. For all plans expected total unmet crates is 4−2(p+q).

We separately score receipts meeting the zone requirements (1,1), (2,1), or (2,2) crates. Joint success is a modeling objective, not a universal fairness measure. We also report each zone's success probability; a joint metric alone can conceal harm to a particular zone.

## Result
For p = 0.80 and q = 0.70, all plans have expected unmet volume 1 crate. The one-crate minimum in both zones is met by the balanced split whenever either route succeeds, with sharp chance [0.80,1.00]. A dedicated route per zone requires both routes, with chance [0.50,0.70]. The same ordering holds in all four fictional marginal pairs. If either zone under the balanced split requires both crates, satisfying both zones now requires both routes under all three plans. In the (2,1) case, sending zone 1's full delivery on route A gives it chance 0.80 vs [0.50,0.70] when balanced; zone 2 instead gets 0.70 vs [0.80,1.00]. This is a recipient trade-off despite identical aggregate volume and identical chances of jointly meeting the higher threshold. Under no law with these marginals is the chance of jointly meeting requirements (2,2) above 0.70.

| Route marginals | Both meet one-crate minimum: split | Both meet one-crate minimum: dedicated | Both meet higher mixed/full requirements: any plan |
|---|---:|---:|---:|
| 0.80, 0.70 | 0.80–1.00 | 0.50–0.70 | 0.50–0.70 |
| 0.95, 0.95 | 0.95–1.00 | 0.90–0.95 | 0.90–0.95 |
| 0.70, 0.60 | 0.70–1.00 | 0.30–0.60 | 0.30–0.60 |
| 0.95, 0.55 | 0.95–1.00 | 0.50–0.55 | 0.50–0.55 |

## Reproduce
Python 3.12, standard library only. Run `python -B -I -S replay.py > rerun.csv`, `cmp results.csv rerun.csv`, and `python -B -I -S verify.py rerun.csv`. The replay computes state-by-state arrivals; the verifier derives formulas from service events and checks the complete distinct row roster as well as all 576 rows. Expected CSV SHA-256: `c1cbc0926de24004a18397ad22cd0e521e63a6fbbf57c3d90e444dada16b7019`.

## Thesis interpretation
The synthetic study shows why the allocation interface should display both total unmet volume and explicit per-zone service requirements, with separate minimum and full-supply indicators. Even with identical expected total arrivals, the allocation that protects both zones' minimum delivery can reduce the probability of supplying a specific critical zone in full. The threshold should come from documented cargo requirements, not be tuned after looking at results. The model does not estimate real route probabilities, needs, timeliness or relief effectiveness. A real evaluation would need route failure dependence, vehicle capacities and compatibility, site-level service needs, horizon definitions, and confirmed receipts. No FEMA outcomes were opened.
