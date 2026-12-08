@@ - **L1.** Simulated allocation at declared and adverse arrival distributions
- **T24.** Synthetic severity-proxy calibration under prevalence and measurement shift

@@ ## Chapter 4 Results
### 3.22 Observation identity, calibration support and useful delivery

The Montpelier verification pairs the original guidance and local warning with approved USGS gauge heights at the exact times and in the original units. The [native-sample comparison](https://github.com/leonmarienga/ML-thesis/blob/fef3fafc1accf887e809e3a064717b6b65b471a5/research/streamflow_vintage/montpelier_stage_keys/REPORT.md) treats a rounded label, an approved archive value and a value used by a forecast as different records. The [offline eligibility guard](https://github.com/leonmarienga/ML-thesis/blob/546355e4166ea4ecd838b92a7b2a94e9598debbb/research/prototype/montpelier_vintage/REPORT.md) also requires the specified observation version and evidence of receipt for that recipient by the decision cutoff. A time that falls before the cutoff is necessary but insufficient. This reconstruction does not estimate public warning lead time.

For the [synthetic coverage study](https://github.com/leonmarienga/ML-thesis/blob/9c0c23138d49e2b7688326a66300c651478bbca9/research/synthetic/proxy_calibration_shift/REPORT.md), give each calibration episode one continuous residual. Compare a pooled upper rank and separate proxy-stratum ranks, with and without a pooled fallback when a stratum is too small. Changing the severe-episode share leaves the residual law within true severity fixed. The predecision severity indicator can nevertheless change the composition of each observed stratum. Report issuance and coverage separately, including the probability that an episode receives a finite bound and that bound covers the outcome. This experiment compares rank rules, not a density-ratio-weighted correction (Tibshirani et al., 2019).

In a separate [single-dispatch simulation](https://github.com/leonmarienga/ML-thesis/blob/e1c4bced51d8d0c8f03a9a7b64859e72f88986de/research/synthetic/bundle_mix_bounds/REPORT.md), there are three delivery zones, two non-substitutable commodities and no route losses. Each zone has four units of reported aggregate demand; the regional stock equals regional demand for each commodity. Enumerate integer shipment plans and every compatible local demand mix. Score each commodity only up to its own local demand, then report useful units system-wide and in the least-served zone. An exact local commodity report can shrink the set of admissible mixes but does not alter the available stock or create a route.

@@ ## Chapter 5 Discussion and limitations
### 4.22 Source identity, uncertainty and commodity-specific service

The [Katrina OIG audit cross-check](https://github.com/leonmarienga/ML-thesis/blob/847e4338970f9814a16201557d34253c1bd67e3b/research/funding_rl/oig_katrina_appendix/REPORT.md) reconciled 97 state-request entries in Appendix L against the body total of 438 assignments, which also includes 341 in support of federal operations (U.S. Department of Homeland Security, Office of Inspector General, 2006). State, assignment type, calendar date and agency give only 78 distinct combinations. Collapsing entries on those fields would discard 19 rows. The audit count excludes several incomplete, amended or fully deobligated actions and its appendix does not expose a signed declaration-level posting history. The three states are part of one event and this inventory adds no comparable monetary outcomes.

At Montpelier, four exact approved samples support five label comparisons. Three agree at the displayed precision. At 09:45 UTC on 11 July 2023, the FEMA graph shows 20.58 ft against 20.65 ft in the approved archive; at 13:45 UTC, the local bulletin shows 21.2 ft against 21.07 ft. The 09:45 sample is 110 minutes after the 07:55 guidance issue, and admitting it at the later 10:46 graph time would still substitute a different observation version. The three authentic cutoff scenarios admit no feature because the exact version and receipt requirements are unmet. Archive differences are retained rather than interpreted as forecast errors or evidence of which values reached a responder.

**Table T24.** Exact fictional upper-bound coverage with 19 low-proxy and nine high-proxy calibration episodes per design. Coverage is conditional on the stated deployment; all three rank policies issue finite bounds in these cases. The pooled rule ignores the proxy.

| Proxy and deployed severe share | Pooled overall | Pooled severe | Stratified overall | Stratified severe |
| --- | ---: | ---: | ---: | ---: |
| Accurate, 10% | 98.00% | 80.00% | 90.00% | 90.00% |
| Accurate, 50% | 90.00% | 80.00% | 90.00% | 90.00% |
| Noisy, 10% | 96.13% | 61.81% | 90.00% | 72.09% |
| Same noisy proxy, 50% | 80.87% | 61.81% | 82.04% | 72.09% |
| Degraded proxy, 50% | 80.87% | 61.81% | 70.15% | 48.32% |

When the high-proxy stratum had only four calibration episodes, its nominal upper rank fell outside the observed scores. With the accurate proxy at 50% severe prevalence, abstention issued a finite bound for 50% of episodes. It covered 90% of issued episodes, so 45% of all episodes received a finite bound that covered, and no severe episode received a finite bound. A pooled fallback issued for all episodes but covered 75% overall and 60% in the severe subgroup. These are exact probabilities under the specified fictional laws, not a validation sample or measured warning coverage.

In the single-dispatch simulation, 2,487 plans and 19 compatible demand mixes give 47,253 plan–mix scores. An aggregate calculation treating commodities as interchangeable credits 12 of 12 units system-wide and four of four in the least-served zone. The best guarantees with non-substitutable commodities are eight of 12 and two of four, attained by the same balanced plan. An exact extreme mix at one zone raises the best guarantees to ten of 12 and three of four. Interior reports do not raise those guarantees in this lattice. These results do not estimate local commodity preferences or real delivery gains.

The [funding reproduction audit](https://github.com/leonmarienga/ML-thesis/blob/000420aec5c971bb59942f5fd0c3d948d9dd09f1/research/funding_rl/reviewer_cards/REPORT.md) reconciled an environment discrepancy in the archived band-count guide. Two library sets reproduced all 4,888 archived predictions byte-for-byte on the tested host. The result summaries differ only in recorded runtime versions. This establishes reproducibility of that comparison, not the strict probability parity required for the separate nested-router transfer, which remains closed.

@@ ## Chapter 6 Conclusion
### 5.15 Evidence requirements for guarantees and fallbacks

A sensor's error rates can remain stable while the residual distribution within its predicted groups changes because the underlying mix of severe events changes. In the fictional experiment, stratifying by a noisy proxy retains smaller intervals on average than pooling but does not protect the severe subgroup. An operational display should separately report which intervals were withheld, which were issued with weak support or fallback, and how coverage is measured. No numerical assurance should carry across deployment regimes without validation.

A similar distinction applies to resource decisions. Counting units across incompatible commodities can conceal a bottleneck even when the stock and demand totals balance and every route is passable. Confirm the commodity mix if it could change the dispatch, and report the conditional service guarantee if it cannot be confirmed. An intervention based on a date match or a local audit ordinal faces a different problem: before attributing that result to a historical decision, first establish the observation version, receipt, or transaction identity that the decision actually used.

@@ ## References
The additional checks make the next validation requirements more specific. Match the original observation version and receipt before admitting a physical feature. Link each signed financial action before aggregating dollars. For rare outcomes, report finite-bound issuance alongside coverage. For logistics, preserve commodity-specific demand and delivery in the objective rather than interpreting interchangeable units as humanitarian fulfillment. The checks constrain how the research framework can be used; none establishes field effectiveness or justifies lifting the FY2025 outcome embargo.

@@ U.S. Government Accountability Office. (2006).
Tibshirani, R. J., Barber, R. F., Candès, E. J., & Ramdas, A. (2019). Conformal prediction under covariate shift. *Advances in Neural Information Processing Systems, 32*. https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html

U.S. Department of Homeland Security, Office of Inspector General. (2006, March). *A performance review of FEMA's disaster management activities in response to Hurricane Katrina* (OIG-06-32). https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf
