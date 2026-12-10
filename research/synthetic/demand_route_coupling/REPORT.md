# RQ4: the same demand and access marginals can hide different service

This is an exact fictional counterexample about the performance of a fixed plan, **not** evidence that a new optimization policy improved allocation. The [fixed protocol](PROTOCOL.md) was saved at 2026-12-10 01:12:10 UTC before running the scored analysis (SHA-256 `344b4bd7c37ec0c8c671897d312ee3272216f06f3098905146dc00d1fa28e25d`). Prior joint-surge and service-threshold experiments varied dependence within demand or within route conditions. Here the entire distribution of each vector is held fixed; only the relation between high demand and access changes. No fitted model, historical funding or embargoed outcomes are inputs.

Eight interchangeable kits can be staged locally or at a central hub. Demand is (8 West, 2 East) or (2 West, 8 East), each with probability 1/2. The West hub route closes with probability 1/2, while the East route stays open. Local stock is always accessible. With `k=0..20`, the probability that high West demand and a closed West hub route coincide is `k/40`; the endpoints represent perfect negative and positive coupling between those two indicators. At dispatch, both state variables are known by construction. Of the feasible shipments, choose the highest minimum zone fill and then maximize total kits. In this small problem extra reachable shipments never reduce fill, so the maximum feasible total is also attainable among the max-min recourse decisions.

| Coupling k | High West and closed West | Expected minimum fill, independence-selected 2/0/6 | Expected kits, same plan | Gap vs law-specific best |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0% | 75% | 8 | 0 pp |
| 5 | 12.5% | 68.75% | 7.5 | 0 pp |
| 10 | 25% | 62.5% | 7 | 0 pp |
| 15 | 37.5% | 56.25% | 6.5 | 0 pp |
| 20 | 50% | 50% | 6 | 0 pp |

The independence-selected plan's expected least-zone coverage thus spans **50–75%** without changing either marginal distribution. The West-high-and-closed state has **25%** minimum fill for this plan (2 West, 2 East, four hub kits unused). Symmetric local stock has **50%** minimum fill in every state and serves six kits in expectation under all couplings. Both plans reach the same worst expected pair (50%, six), but their state-level minima differ; the selected robust placement is not uniquely supported. At independence, three allocations tie on the two expected objectives. At the fully positive endpoint there are 25 such ties, also the set of ties under the specified robust objective. The same tie rule selects 2/0/6 as both independence and robust winner. Freezing the independence-selected placement incurs **zero opportunity loss** against all law-specific optima in this fixture. Since each fixed placement's expected score is affine, endpoint dominance by this plan extends to the entire admissible interval, including unscored interior points. This null optimization result matters: a dependence error can materially misreport service even when it changes no recommendation.

## Replay and scope

```sh
python -I run.py /tmp/rq4-coupling
python -I verify.py /tmp/rq4-coupling
for f in WORLD LAWS SUMMARY; do cmp "$f.csv" "/tmp/rq4-coupling/$f.csv"; done
```

Two batches of generated ledgers were byte-identical. An independent verifier tests attainable coverage thresholds, rather than enumerating all shipments, and scores all 180 recourse rows, 945 law/placement pairs and 84 summary rows. A deliberately altered score was rejected. The coverage column in LAWS and SUMMARY is a fraction scaled by 320, not a percentage. SUMMARY's tie count is at policy selection (0 for the unoptimized symmetric baseline), not at dispatch. The results assume the two demand regimes, intact local depots, a single vulnerable route, no time loss/cost, and full dispatch information. A follow-up could examine both routes, complementary supplies or uncertain route reports; no evidence justifies changing a real policy or the sealed review package. Frozen Track A and all 143 reserved FY2025 outcomes untouched.
