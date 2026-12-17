# Zone aggregation can hide an unmet service floor

**RQ4 | Exact fictional logistics study, not field evidence.** We applied the [fixed design](PROTOCOL.md) to one three-community network. Each reporting partition sees exactly the same feasible plans. Scores range over 559 feasible plan/capacity/stock combinations, 1,677 checks of total-coverage invariance under regrouping and 27 selected plans. Every optimizer choice was cross-checked using separately enumerated integer-scaled ranks.

Across the 18 coarse policy/cell combinations, 10 selected plans reached at least half of demand in every **reported group** while failing that floor in at least one physical community. Eight such flags occurred where B physically could not get half of demand; two others depended on which reported-optimal plan was chosen. This count describes the constructed grid, not a risk rate or uncertainty interval.

- At B capacity 0 and stock 8, AB|C reports 50% minimum coverage after shipping (6,0,2), although B receives nothing. The atom-level policy ships (5,0,3); no rule can meet B’s floor when access is zero.
- At B capacity 2 and stock 8, a true half-demand floor is **feasible**. The atomic policy chooses (4,2,2); A|BC reports the same 50% minimum for both this plan and its lexicographic choice (4,0,4). A coarse tie can therefore hide either no service or half service to B without changing total coverage.
- At B capacity 1 and stock 10, A|BC's chosen plan reduces the second-worst atom-level coverage from 75% to 62.5%, at unchanged total coverage. At capacity 0, stock 10, AB|C instead changes the dispatch with **no** drop in that second-worst score. Aggregation does not always harm this metric.

Demand-weighted total service is invariant to how a fixed plan is grouped, unlike the minimum. For a decision-support display, show the geography and denominator beside any minimum. Preserve physically constrained communities, show coarse-optimal ties when plans differ at smaller support, and label cases where no feasible plan meets the finer floor. Do not infer household equity from this three-community example. The counters cover no funding outcomes, participants, actual roads or aid.

Reproduce from this directory with `python -IB study.py | cmp - outcomes.csv`. The protocol as saved before enumeration had SHA-256 `36717a233e344001bacdfc157b326529273fe6352c38a5101a90a8b7dbf1558a`.
