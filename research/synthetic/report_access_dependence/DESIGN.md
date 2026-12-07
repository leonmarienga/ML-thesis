# RQ4: when a missing request is linked to a blocked route

**Fictional mechanism test, not humanitarian or field evidence.** Earlier request-undercount, fixed-marginal route-dependence, and one-check budget studies varied different mechanisms. This exercise varies only the dependence between a request arriving and the ability to reach that same zone while holding both marginals fixed. No old research population, funding record, or held-out field observation enters the model. Design and weights are defined before program execution; these constructed scenarios are not an independent external test.

## Action, information, and law

A always needs three crates and is reachable. B needs three or five with equal probability, independent of the request indicator R and route indicator C. Four crates are available for one dispatch. Choose integer b from zero to four, send b to B and min(3,4−b) to A; unspent crates remain unused in this single horizon. B receives min(b,need) if open, otherwise zero. Excess is not service. There is no rerouting. A known B request reveals its exact need; a missing request reveals nothing about that need in this fixture. Route state is unknown at dispatch and no actual state is an input to the rules.

P(R=1)=1/2 and P(C=1)=3/4 in every law. With j=P(R=1,C=1), the ordered (R,C) masses for (0,0), (0,1), (1,0), (1,1) are j−1/4, 3/4−j, 1/2−j, j. Evaluate all 11 exact j values 10/40 through 20/40. The independent reference law is 15/40. In the missing-request group the conditional chance of access spans [1/2,1]. All policies use the same visible-request rule, which optimizes under the marginal 3/4 opening chance; do not retune it to the alternative laws.

## Fixed decision rules and outcomes

For all policies, objective U = minimum zone coverage (fractions of true local need) + w × total useful crates. Compare weights 1/4, **1/2 primary**, and 1, without post hoc selection. Dispatch and useful volume are separate. Ties prefer smaller b.

- **Observed-only** sends zero to B if the request is missing, preserving the known-only request baseline.
- **Overflow** sends one to B if missing while preserving A's three crates; this simple baseline isolates whether optimizing over uncertain demand adds value over spending only the otherwise idle crate.
- **Independence** optimizes on the fictional half-and-half latent demand prior and marginal 3/4 access, not a realized hidden label or route.
- **Bounded access** optimizes the lower bound of expected utility over the two endpoints of conditional access when a request is missing. The endpoint calculation is exact because expected utility is affine at a fixed action. Demand support/prior and the reachability marginal are assumed; there is no claim calibration.
- **Law-informed diagnostic** optimizes missing-case action under the true conditional probability for that *law*, not the realized hidden demand/access. It retains the same visible rule and is excluded from deployable-policy comparisons.

Primary comparison: Independence vs Bounded access across the 11 paired laws, with lower-bound score and any rank reversal explicitly retained. Report service in both all-need minimum fraction and useful crates, including the case with missing request and route closed. Count each law separately; do not treat the eight weighted states per law as observed data or estimate a confidence interval. Check exact marginals, action invariance away from the law-informed diagnostic, and all confusion-prone score and stock constraints. No assumption that reduced route access is the only cause of missing reports. In the actual thesis, deployment would require authentic evidence on request completeness, access probability and how the two relate. No Track A or FY2025 materials are read.
