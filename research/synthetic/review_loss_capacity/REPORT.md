# Screening with finite review capacity and uncertain reviewer error

**Exact fictional design stress test; no people, funding labels or learned reviewer parameters.** Six cases have constructed event probabilities (A–F: 10, 12, 45, 55, 3, 25 percent). An automatic binary action costs 8 for a missed event and 1 for a false alert, zero otherwise. With no capacity constraint on alerts themselves this implies a threshold of 1/9. Reviewing an item replaces its automatic action with a scripted binary decision whose sensitivity and specificity vary by case and by scenario. At most two items can be reviewed. The target here is expected alert error cost, not dollar loss, receipt of aid or satisfaction.

The nominal and shifted rates in `fixture.mjs` deliberately span both stable and deteriorating review. The shifted B sensitivity was lowered in constructing a discriminating example; these are illustrative parameters, not a pre-registered empirical comparison. Policies are selected before knowing the regime. Uncertainty rankings select two items nearest either 0.5 or the asymmetric decision threshold. The two loss-based selectors optimize either nominal loss or the larger of the two scenario losses, over all feasible subsets including no review. No labels, outcomes or regime information are observed at selection in the fixture, but the two error-rate profiles are supplied assumptions, not estimated information available in actual use.

| Review policy | Cases reviewed | Nominal loss | Shifted loss |
| --- | --- | ---: | ---: |
| Automatic only | none | 3.6700 | 3.6700 |
| Closest to 0.5 | CD | 3.2040 | 5.1850 |
| Closest to automatic threshold | AB | 2.1358 | 2.8560 |
| Minimum nominal loss | AB | 2.1358 | 2.8560 |
| Minimum worst loss across scenarios | AF | 2.3990 | 2.8305 |

Closest-to-even review improved the nominal loss relative to no review but substantially worsened it under shift. The asymmetric threshold selected the same cases as the nominal optimizer in this example, not necessarily in general. Worst-scenario optimization substituted F for B, saving only **0.0255** in the shifted scenario while losing **0.2632** nominally. This is a comparison of assumed losses, not a reason to prefer one policy without evidence about reviewer errors and review costs. With a cost of 0.3 per review, worst-scenario optimization uses one slot, and at 0.6 it leaves both unused. A review limit is not a requirement to use all slots.

**Verification.** The closed-form expected missed-event and false-alert costs were evaluated in integer units of 1/10,000. For each of 22 feasible subsets in both regimes, a separate BigInt enumeration of all 4^6 joint true-event/decision states verifies both unit probability mass and exact expected loss under the constructed factorization. Run `node research/synthetic/review_loss_capacity/fixture.mjs`; hosted JavaScript ran for this checkpoint. The expected sum is additive; the modeled independence is not evidence for independent disaster episodes. `RESULTS.json` retains all bounded subsets and integer review-price checks.

A future evaluation should lock alert harms and review budget, measure conditional reviewers' gains and possible harms against an automatic baseline at the same cutoff, and report workload, misses and false alerts separately. Record nonresponse or elapsed time as outcomes of the review regime, not as automatic successes. Real human-only or hybrid effects require a prospectively authorized study with independent comparators; this fixture supplies none. No model promoted, frozen Track A and FY2025 embargo unchanged, no change to the sealed review edition.
