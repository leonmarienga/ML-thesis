# Evidence resolution and allocation guarantees

**Post-release manuscript source, 7 December 2026.** Companion to the [Warning Clock and Gauge Evidence edition](https://github.com/leonmarienga/ML-thesis/blob/7374fb95b311f2533a6c619c8268fc053490dd00/research/manuscript_hydrology/clock_control_revision/release/REPORT.md). The passages below are ready for editorial integration, not incorporated into the already sealed Word, PDF, reader, or notebooks. No changes to frozen Track A or the 143 reserved FY2025 outcomes.

## Chapter 3 · Methodology: add after the fixed-calendar warning audit

The audit was repeated at a different gauge and warning office using Cedar Rapids, Iowa (USGS 05464500; forecast point CIDI4), over January–March 2022 UTC. The gauge and quarter were locked in advance, and the queried flood-product roster was preserved before accessing stage. Approved stage measurements were evaluated both on the original half-hour grid and at the retained intervening quarter-hour timestamps. Empty product responses were coded as archive observations, not as evidence that no message was issued or received. The analytic comparison used 12.0 ft; historical equivalence to the operational flood category and gauge datum was not certified. No gap was imputed.

## Chapter 3 · Methodology: add to RQ4 allocation evaluation

In the fictional single-dispatch experiment, a policy maps each of three observable states (missing request, reported need of three crates, reported need of five) to an integer shipment of zero to four crates to the uncertain zone. An unreported need or realized route state is never an input. The expected utility combines the minimum of the two true-need coverage fractions with weighted useful deliveries, at weights 1/4, 1/2 (primary) and 1. All 125 mappings were evaluated at 11 joint laws with the same request and access marginals. For mapping π let V(π,j) be its expected utility when j is the probability of both a request and access. The maximin comparison maximizes minⱼ V(π,j); the regret comparison minimizes maxⱼ[maxₚ V(p,j) − V(π,j)]. The varying p in this latter expression is a law-specific diagnostic mapping, not a feasible rule with access to hidden need or route outcomes. Both strata are evaluated under the same law. V is affine in j, and the regret of a fixed mapping is convex in j, so endpoint checks bound the entire continuous dependence interval.

## Chapter 4 · Results: append to the fixed-calendar warning audit

The [Cedar Rapids negative control](https://github.com/leonmarienga/ML-thesis/blob/4cd7a243b0cf03c88c506837cb07fd752883f376/research/streamflow_vintage/cedar_rapids_locked_cohort/stage_result/REPORT.md) retained 4,308 of 4,320 planned half-hour positions and 4,307 intervening quarter-hour observations (8,615 of 8,640 quarter-hour positions combined). The two half-hour gap runs each contain six missing positions. The maximum sampled height was 5.38 ft on the half-hour grid and 5.39 ft when intervening observations were retained (26 March at 07:15 UTC). No admitted sample reached the fixed 12.0-ft level. All 28 archived FLW/FLS queries returned empty ZIPs. The audit therefore supplies a cross-office check of sampling and archive logic; it does not estimate warning performance or verify public receipt.

## Chapter 4 · Results: append to RQ4 robustness

In the [full-policy stress test](https://github.com/leonmarienga/ML-thesis/blob/c017a92eae2664b2823a9838c2a9bbb1e040579c/research/synthetic/joint_report_access_policy/REPORT.md), the nominal independence rule, maximin rule and minimax-regret rule all uniquely selected shipment vector (2,2,2) at the primary weight. The lower bound for expected utility was 43/20 for that rule, compared with 121/60 for the rule that safeguarded the missing-request group. This second rule, (1,2,2), raised the lower bound for expected utility *conditional on a missing request* from 53/30 to 113/60 but increased worst all-case regret from 7/120 to 23/120. The nominal rule also remained a full-objective optimizer at the two prespecified alternative weights. These computations describe constructed laws, not observed service.

## Chapter 5 · Discussion: two limits with different remedies

The higher sampled peak in Cedar Rapids is evidence that temporal aggregation can alter the reported maximum even when the threshold decision is unchanged. It cannot rule out an exceedance between measurements or during gaps. Empty results in a product archive likewise cannot establish that no operational warning was sent. The next physical validation requires a separately selected positive forcing case, authenticated gauge and historical category information, and explicit separation of bulletin authorship, release and recipient time.

The allocation result distinguishes conditional protection from overall robustness. Joint dependence reallocates expected access between the uncertain zone's reporting states, so an improvement in the missing-request stratum can coexist with weaker worst overall performance. If protecting such a group is a normative requirement, its service floor should be specified and reported as a separate constraint, together with the implications for other groups and total useful deliveries. A utility weight in this constructed example does not settle that choice, and the result is not a rule recommendation. Field assessment would need measured request completeness, reachability and unmet need.

## Chapter 6 · Conclusion: bounded evidence statement

The follow-up analyses clarify when evidence should be withheld from operational claims: an archive with more frequent observations still does not establish dissemination or continuous absence of flooding, and a simulated improvement conditional on missing requests does not establish a system-wide or field benefit. The framework therefore keeps authentic evidence coverage, simulated objectives and human approval visible as separate elements. These checks do not change the funding benchmark or establish prospective performance.

## Evidence replay

The checked summary table is in [EVIDENCE.tsv](EVIDENCE.tsv). A clean replay takes three exact pins and derives only the numbers used in this addendum; it does not rerun the field data pipeline or the allocation experiment. See [provenance and instructions](VERIFY.md).
