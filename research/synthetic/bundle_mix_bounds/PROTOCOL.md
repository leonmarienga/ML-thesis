# RQ4: geographic coverage guarantees under hidden commodity mix

Freeze a small synthetic reference before enumerating results. Aggregate
reported demand is four units in each of three destinations. There are six
units of each of two non-substitutable commodities at a single depot and
at most four total delivered units per destination. All stocks and demand
are integer, all routes available, one dispatch, no recourse and no
delivery loss. Regional total demand is exactly twelve in all scenarios:
each commodity's regional demand is six. With only these aggregates,
local commodity A demand is any x=(x1,x2,x3) in {0,...,4}^3 with sum 6;
B demand is 4-x_i. This is constructed information loss, not missing
requests, forecasting probabilities, observed need or field arrangements.

Admit all nonnegative integer plans with per-destination cap 4 and
commodity caps 6; unused inventory is allowed. Beneficial service at
zone i is the sum across the two commodities of min(dispatched,
same-commodity demand). Its fraction is divided by four. Extra units
do not substitute and give no credit. Compare the wrongly fungible benchmark
(count shipped as useful up to four regardless of category), a fixed
balanced per-zone split (2+2), and complete exact enumeration of all plans
for (i) worst total beneficial service and (ii) worst minimum geographic
coverage. Show all ties and the ranges of the off-objective score.
Construct an explicit worst-case witness for aggregate-optimal plans; do
not assume uniform demand probabilities. As a refinement, add a fictional
exact predispatch commodity breakdown for zone 1; solve each of the five
possible readings independently under the conditional feasible roster.
No future realizations are disclosed to the policy. Empty sets, if any,
are not repaired. No reinforcement learning or formal field recommendation.

Use independent cross-check of sum/cap rosters, paired time-free scenario
bounds and exact integer objective ordering; test a false substitution
checker with two matched-total plans. Archive protocol, scripts, all
summary/tie ledgers and reports. Relate findings to the difference between
funding, demand counts, useful delivery and aid effect; do not extrapolate
the magnitudes. Frozen Track A and all reserved FY2025 outcomes unopened.
