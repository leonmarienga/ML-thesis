# AI-Assisted Decision-Support Framework for Disaster Relief Resource Allocation Under Uncertainty

Leon Marienga | MSc Computer Engineering | European University of Lefke | Process and implementation evidence revision, 1 December 2026 (manuscript source; not formal submission)

## Abstract

Disaster relief decisions must often be made before the extent of damage, available resources or unmet needs is known. Historical government obligations provide a record of administrative action, but not a direct measure of need. This thesis develops a research framework that keeps those quantities separate. It reconstructs a historical FEMA Mission Assignment benchmark, evaluates whether physical and administrative evidence improves forward obligation prediction, and compares relief allocation policies in simulations informed by household survey evidence. The frozen six-band benchmark reproduced 830 correct classifications in 912 cases (91.01%); the reported amount overlay reproduced mean absolute error of $5.015 million. These are retrospective reconstruction results: the final historical routing includes rules whose eligibility used the held record's true obligation amount. In a matched forward comparison of 376 declarations, additional hazard linkages improved raw accuracy but reduced balanced accuracy, with no clear improvement in dollar error. An exploratory 20× weighting strategy reduced high-obligation error on an examined signed-action cohort, but its uncertainty and false alerts limit use. The coastal hybrid did not consistently outperform its real-data baselines. In 48 simulated transport scenarios, a geographic service floor reduced the worst geographic shortfall at the cost of coverage in the highest-vulnerability zones. The principal contribution is a reproducible process for testing these components and withholding claims when timing, measurement or independent validation is inadequate. The evidence supports use as a research and scenario-comparison framework, not as an operational allocation system.

**Keywords:** disaster relief; FEMA Mission Assignments; chronological validation; prediction uncertainty; humanitarian logistics; decision support.

## Contents

- [Abstract](#abstract)
- [Chapter 1 Introduction](#chapter-1-introduction)
- [Chapter 2 Literature and conceptual framework](#chapter-2-literature-and-conceptual-framework)
- [Chapter 3 Methodology](#chapter-3-methodology)
- [Chapter 4 Results](#chapter-4-results)
- [Chapter 5 Discussion and limitations](#chapter-5-discussion-and-limitations)
- [Chapter 6 Conclusion](#chapter-6-conclusion)
- [References](#references)
- [Appendix A Reproduction and claim tracing](#appendix-a-reproduction-and-claim-tracing)
- [Appendix B Allocation frontier](#appendix-b-allocation-frontier)
- [Appendix C Prospective tabletop evaluation](#appendix-c-prospective-tabletop-evaluation)
- [Appendix D Implemented formulations](#appendix-d-implemented-formulations)
- [Appendix E Retrospective physical records and decision-time provenance](#appendix-e-retrospective-physical-records-and-decision-time-provenance)
- [Appendix F Incomplete requests and simulated minimum service](#appendix-f-incomplete-requests-and-simulated-minimum-service)
- [Appendix G Conditional service loss after dispatch](#appendix-g-conditional-service-loss-after-dispatch)
- [Appendix H Archived cyclone rainfall on common land support](#appendix-h-archived-cyclone-rainfall-on-common-land-support)

- [Appendix I Funding research evidence map](#appendix-i-funding-research-evidence-map)

- [Appendix J Hydrology and road evidence chain](#appendix-j-hydrology-and-road-evidence-chain)

- [Appendix K Archived Saint Helena forecasts and clean replay scope](#appendix-k-archived-saint-helena-forecasts-and-clean-replay-scope)

- [Appendix L Decision-time evidence and allocation under uncertain arrivals](#appendix-l-decision-time-evidence-and-allocation-under-uncertain-arrivals)

- [Appendix M Rainfall response and early-action implementation evidence](#appendix-m-rainfall-response-and-early-action-implementation-evidence)

## List of figures

- **F1.** Evidence and decision framework
- **F2.** Historical routing and amount specialists
- **F3.** Chronological split and episode-purge audit
- **F4.** Hazard source and measurement gates
- **F5.** Reviewer verification paths
- **F6.** Historical routing and concentration of amount error
- **F7.** Matched forward ablation
- **F8.** Matched interval coverage and width
- **F9.** Simulated transport policy frontier and service floor
- **F10.** Offline prototype in the closure scenario view
- **B1.** Empirical transport allocation frontier

## List of tables

- **T1.** Historical feature coverage
- **T2.** Validation cohorts and endpoints
- **T3.** Model lineage and evidence status
- **T4.** Error of the three archived amount stacks
- **T5.** Exact-band results in the forward comparison
- **T6.** Physical measurement and timing checks
- **T7.** Synthetic transfer and catastrophic-obligation gates
- **T8.** Interval coverage and width
- **T9.** Simulated allocation preference profiles
- **T10.** Reviewer claim-to-evidence map ([companion guide](REVIEWER_START_HERE.md), not repeated in the manuscript)
- **T11.** Portable reviewer verification scope

- **T12.** Reported wildfire staffing: archival comparisons and pagination sensitivity

- **T13.** Archived Canadian wildfire growth: two strictly separate comparisons
- **T14.** Forecast/advisory archive timing feasibility by fixed cutoff
- **T15.** Reported and underlying service under matched request undercount
- **T16.** Service-floor bounds under valid and misspecified ceilings
- **T17.** Mean least-served-zone coverage under modeled post-dispatch loss
- **T18.** Archived cyclone rainfall on common land support

- **T19.** Funding architecture, screening and one-step correction sensitivity

- **T20.** Retrospective streamflow and persistence on common episode support

- **T21.** Archived Saint Helena discharge: deterministic and ensemble point errors

- **T22.** Expected route decision loss under a one-check budget

- **L1.** Simulated allocation at declared and adverse arrival distributions

- **M1.** Observed-rainfall response reconstruction at Eden at Sheepmount
- **M2.** Synthetic budget and mechanism mismatch

## Chapter 1 Introduction

After a disaster, a relief team may know which counties were designated for assistance without knowing which roads are passable or which households lack safe water. Even when those observations become available, the team may not know what stock will arrive before the next dispatch. A single estimate cannot resolve these different uncertainties. An estimate of historical obligations can inform resource planning, but it cannot say where to send water or whose request should be served first. Those decisions also depend on observed needs, available inventory, transport conditions and priorities that a decision-maker can inspect and change.

The study has five research questions and matching objectives.

1. **RQ1.** Can the historical six-band FEMA benchmark be reproduced, and does time-valid physical or exposure evidence improve forward obligation prediction?
2. **RQ2.** Can authentic hazard data, training-only augmentation, or physics-informed transfer improve a declared physical or rare-obligation target on independent episodes?
3. **RQ3.** How well do uncertainty intervals and review flags describe risk, particularly for rare and large obligations?
4. **RQ4.** How do feasible policies trade off total service, high-vulnerability service and least-served-zone coverage under inventory and transport constraints?
5. **RQ5.** Can a reproducible human-in-the-loop prototype make uncertainty, evidence provenance and policy trade-offs visible without using historical obligations as measures of need?

![Figure F1. Administrative, physical and logistical evidence roles in the research framework.](figures/F1-evidence-decision-framework.svg)

**Figure F1.** Administrative obligations are an accounting reference, physical measurements verify hazard quantities, and service simulations use separately specified needs and constraints. The research viewer presents these outputs with their assumptions. It does not authorize dispatch or equate a simulated allocation with supplies received.

The research concerns U.S. FEMA declarations in the historical benchmark. Auxiliary physical studies use event-specific measurement domains; the allocation study uses separate survey-informed synthetic scenarios. None is treated as a representative sample of global disasters. The framework is intended to show which findings are reconstructible, which comparisons are exploratory and which operational claims the evidence does not support.

## Chapter 2 Literature and conceptual framework

### From hazard observation to assistance

Pekel et al. (2016) used Landsat imagery to reconstruct where surface water had occurred and how it persisted over decades. Tellman et al. (2021) developed a different product: event-specific flood extent estimates for 913 large floods, linked to gridded population. The first design informs the background distribution of surface water; the second connects a discrete event to potential exposure. Matching a flood to the correct place and date is therefore part of the estimand, not simply a data-cleaning step. Smoke, clouds, sensor gaps, unstable boundaries and mismatched time resolution can also change which events are observable. Even an event extent over a populated area does not identify households reporting unmet needs. Distinguishing physical observations, inferred footprints, exposure proxies and household evidence is necessary before using any of them as inputs to relief allocation.

The 2024 FEMA Mission Assignments policy describes a mechanism for directing federal assistance and arranging reimbursement (Federal Emergency Management Agency, 2024). The signed ledger used in this thesis concerns obligations and their revisions. Economic damage, expenses incurred or reimbursements paid are different financial measures. An elapsed analysis window and observable actions are needed to interpret a net amount, and a missing public action does not prove there was no obligation. Linking authentic physical evidence to an obligation model can provide an explanatory measurement, but it neither changes this endpoint nor automatically creates a valid decision-time feature.

### Hierarchical prediction, imbalance and physical transfer

Tree ensembles address different modeling problems. The two-stage XGBoost design can fit a binary model for whether the historical amount is positive and a separate model for how large it is, using the boosted-tree method of Chen and Guestrin (2016). ExtraTrees introduces randomization in candidate variables and split points (Geurts et al., 2006), and supplies the archived mid-band amount model in this thesis. Those are methods for fitting nonlinear functions; neither removes the effect of label-dependent routing, cohort imbalance or delayed data availability. Routing into bands can make each subproblem easier to interpret, while sending a declaration to the wrong specialist can create a large downstream dollar error. Evaluation therefore needs both the routing confusion and the end-to-end amount error.

Chawla et al. (2002) studied oversampling for imbalanced classification, and Branco et al. (2017) adapted data-level rebalancing to continuous outcomes. The suitability of those methods here depends on the independent events from which synthetic analogues are drawn. Repeating, reweighting or interpolating a few declarations does not add independent disasters or validate the appropriateness of a new dollar label. This thesis separates the training-only effects of weighted or synthetic records from the number of independent held episodes, and compares simpler real-only controls before entertaining more complex generators.

A multifidelity design instead tries to pair inexpensive approximations with more credible evidence that can assess their discrepancy (Peherstorfer et al., 2018). The coastal study uses that logic at the level of a physical quantity: train with a simplified prior, compare persistence and real-only baselines, and test on held storms with measured water levels. Colocated measurements, comparable vertical references and compatible time windows are prerequisites. Even if this design improved water-level prediction, a separate evaluation would be necessary before claiming value for predicting signed obligations. It cannot justify synthetic historical funding labels.

### Prediction intervals and time shift

Conformalized quantile regression fits lower and upper conditional quantiles and calibrates their joint nonconformity on separate examples (Romano et al., 2019). Its finite-sample guarantee is marginal under the relevant exchangeability assumptions. An interval that covers roughly the nominal fraction overall need not cover the largest historical dollar outcomes at the same rate. Barber et al. (2023) study explicitly modified conformal procedures and coverage gaps under departures from exchangeability. The thesis does not assume those modifications were applied to its archived split. Instead, it measures coverage and width on chronological held populations, reports misses in the tail, and keeps the effect of a manual review flag distinct from formal interval coverage.

### Humanitarian logistics, uncertainty and decision support

Holguín-Veras et al. (2013) propose accounting for deprivation alongside logistics cost. The USVI assessments of Schnall et al. (2019) show how separate household surveys can inform unmet service needs. The simulator here uses survey-informed scenarios but does not estimate the surveys' actual households' deprivation costs or reconstruct dispatch and receipt. Rather than assign a single price to all shortfalls, the experiments show overall, high-vulnerability and least-served-zone service on the same cases. A geographic floor expresses one preference and operates only on feasible shipments; it cannot open a closed route.

Related operations research treats warehouse location, inventory prepositioning and vehicle routing as separate decisions. Balcik and Beamon (2008) select distribution centres and quantities to stock before demand is realized. Rawls and Turnquist (2012) tie prepositioning to short-term shelter delivery with uncertain demand and explicit service-reliability constraints. Huang et al. (2012) evaluate routing under separate objectives for efficiency, timely service and equity. The transport simulation here holds the depot and route structure fixed and varies capacity, arrival yield, inventory and dispatch priorities. It cannot choose warehouse sites, produce a vehicle itinerary or certify a prepositioned inventory plan. Those capabilities would require a different model and network and fleet evidence.

Risk measures such as conditional value-at-risk allow a policy to place more weight on the upper tail of a planning loss (Rockafellar & Uryasev, 2000). Here a scenario-tail penalty concerns unmet synthetic service, not historic funding intervals. It also differs from the legacy DQN experiment. The deep Q-network of Mnih et al. (2015) estimates action values from interaction to guide discrete choices under cumulative reward. In the archived budget environment, that policy adjusted a model recommendation by a multiplier against a reference amount and a hard budget cap. Reward, error against obligations and real service delivered are different endpoints; improvement in one does not establish improvement in the others.

Vaccaro et al. (2024) distinguish performance relative to unaided humans from performance relative to the better of unaided humans and AI alone. That distinction motivates an unaided arm, a frozen optimizer and an assisted arm on comparable cases. A pre-advice and post-advice log can describe changes after advice, but without the unaided and optimizer comparisons it cannot establish complementarity. The thesis provides a prospective protocol and a scripted evaluation for inspecting trade-offs; it does not infer how human participants actually perform.

The CAMELS-GB v2 data paper specifies how catchment rainfall and averaged discharge share the ending-hour timestamp while retaining distinct physical meanings (Coxon et al., 2026). This enables a retrospective process test, but matching timestamps do not make future observed rainfall available at forecast issue. Documentary anticipatory-action evidence likewise should not collapse rule design, local selection and delivery into a single outcome. Appendix M develops these distinctions.

## Chapter 3 Methodology

[Appendix D](#appendix-d-implemented-formulations) gives the versioned equations for the distinct financial, verification and simulated-service tasks implemented here.

### 3.1 Historical estimand and covered cohort

The frozen FY2010–2024 workbook contains 971 declarations, of which 59 Biological records are outside the 912-case router population. The archived benchmark uses bands with lower bounds of $0, $100,000, $1 million, $50 million, $200 million and $500 million. The original workbook's negative totals are clipped to zero under the original convention. Four retained prediction-component archives are combined with the fixed overlay; files, keys, target values and amounts are checked against the archived outputs. Leave-fiscal-year-out folds can include years subsequent to the held fiscal year. This benchmark is consequently a reproducibility target and cannot be used to establish decision-time forecast accuracy.

**Table T1.** Selected nonmissing historical linkages in the frozen FY2010–24 feature audit. The first row uses all historical declarations (including Biological records); other rows use the stated incident type. A missing value means this audit did not populate the feature, not an absence of hazard. These counts are neither decision-time coverage nor an assessment of forecasting accuracy.

| Source or feature | Denominator cohort | Linked / total | Time basis or limit |
| --- | --- | --- | --- |
| OpenFEMA and Census designated-county population | all historical declarations | 805/971 | Revised geography and population; not affected population |
| NHC storm wind | Hurricane | 86/108 | Archived post-event best track |
| NHC storm wind | Tropical Storm | 6/9 | Archived post-event best track |
| NHC storm wind | Typhoon | 0/6 | Absent in this pipeline; not no typhoon wind |
| MTBS burned area | Fire | 4/33 | Derived from published post-event perimeter |
| USGS earthquake linked magnitude | Earthquake | 2/8 | Retrospective candidate linkage |
| NOAA reported measured gust | Severe Storm | 123/430 | Final reports; retrospective candidate |
| NOAA reported EF | Tornado | 25/27 | Final reports; retrospective candidate |
| Daymet point 24-hour precipitation | Flood | 87/198 | Retrospective gridded estimate |
| USGS daily discharge anomaly | Flood | 11/198 | Retrospective gauge join; candidate linkage |

### 3.2 Six-band router and dollar specialists

The router maps fiscal-year and declaration evidence into one of six half-open dollar bands, then passes its predicted band to a distinct amount estimator. The replay combines saved predictions using one-to-one declaration keys and consistent fiscal years and actuals. It does not refit the router. The original amount stack uses outer-training medians in the first two and fourth bands, a log-dollar 900-tree ExtraTrees model in the third band ($1M–<$50M), and separate specialists in the two largest bands. The $200M–<$500M specialist separates $200M–<$300M from $300M–<$500M and retains historical caveats about a small development sample and related-event donor information. The $500M+ estimator selects an analogue configuration using inner fiscal-year splits within the outer training fold; the historical outer fold itself is not chronological.

Two accepted low-band overlays hold the router fixed. The first combines a positive-obligation classifier and a regressor for positive amounts; classifier choice, probability cutoff, regressor and shrinkage are selected in inner fiscal-year splits. The second uses a dedicated amount regressor with optional shrinkage toward an outer-training median. A later $50M–<$200M hybrid chose candidate regressors and analogues arrayed against a median control while masking the outer held-row amount in the amount calculation. That variant stays research-only. Oracle-band diagnostics that use the actual band do not estimate router-plus-estimator performance.

Four late rule audits for Severe Ice, Fire and two Hurricane adjustments filtered the candidate hazard subset using actual cleaned obligations below $50 million before making the held-year split. That outcome-dependent filter governs test-row eligibility, even if each rule's thresholds are selected on training rows. The preserved 830/912 result is therefore an exact reconstruction of historical artifacts, not a target-blind evaluation. Removing a few historical adjustments does not identify a new unbiased score. The source and archived version chain are documented in the [six-band methodology crosswalk](SIX_BAND_METHODOLOGY.md).

![Figure F2. Frozen historical six-band router and amount version lineage.](figures/F2-frozen-router-lineage.svg)

**Figure F2.** The three archived dollar stacks use the same router. The first two amount replacements were retained; the middle-band hybrid remained research-only. These changes do not repair the outcome-conditioned eligibility of the historical router. The high-band specialists are not generic medians.

### 3.3 Forward alternatives and decision-time validation

The forward research uses earlier fiscal years only and purges shared episodes and overlapping incident periods where specified. Matched feature comparisons evaluate the same held declarations, and nested model selection and uncertainty calibration are confined to eligible earlier observations. Comparisons include regularized linear models, Extra Trees, Random Forest, histogram gradient boosting, hazard-specific experts, hard and soft specialists, hybrid medians and model averaging. Inner validation selects band models by macro F1 and amount models by dollar MAE. A paired bootstrap resamples connected event groups, rather than treating related declarations as independent. The estimates are described as retrospective when feature versions could not be verified as available at the prediction time. Later final reports and revised hazard records are excluded from claims about issuance time. The prospective evaluation remains locked: 143 FY2025 records are reserved without outcomes; the major-declaration subset supplies the primary prospective comparability scope, subject to documented release, timing and maturity requirements.

![Figure F3. Archived Track B purged rolling-origin folds.](figures/F3-forward-split-audit.svg)

**Figure F3.** In this Track B split, training uses only earlier fiscal years and cases that end strictly before the earliest held incident start or declaration date, whichever is earlier. A missing training end is replaced by its incident start. Connected events that appear in the held fold are excluded from training. The six held cohorts total 376 declarations; training sets overlap across origins. The displayed end-to-start gap is an audit summary, not a certified feature-release window.

For the separate elapsed signed-action endpoint, declaration keys, action identity, sign, scope and reporting horizon are checked before summing actions. Eligibility requires a 36-calendar-month interval and another 90 days for reporting. A public archive retrieved later is not itself proof of what could be observed at each earlier forecast origin. Precoverage workbook zeros remain unchanged for the historical reconstruction, but 223 such records are marked unavailable under the separately versioned forward eligibility policy. An unverified absence of public records is not a verified zero.

**Table T2.** Distinct evaluation populations and endpoint clocks. The same number of cases does not imply the same feature snapshots, predictions or scientific question. None of the cohorts opens the reserved FY2025 outcomes.

| Analysis | Test years | Cases | Endpoint | Design and scope |
| --- | --- | --- | --- | --- |
| Frozen Track A | FY2010-24 | 912 | Clipped workbook obligation and six bands | LFYO can use later years; four held-amount eligibility filters |
| Matched Track B ablation | FY2019-24 | 376 | Archived workbook obligation proxy | Earlier fiscal years and episode purge; retrospective inputs not certified as of origin |
| Target-blind replacement | FY2019-24 | 376 | Archived workbook obligation proxy | Past-only episode-disjoint held-label invariant; already examined historical population |
| Signed endpoint comparison | FY2019-23 | 135 | Signed actions through 36 months and 90 additional days for eligibility | Past-only eligible earlier groups; no FY2024 row cleared held outcome screen; publication vintage not certified |
| Matched interval audit | FY2020-24 | 308 | Archived workbook outcome | Same scoring rows across two calibration histories; not identical estimators or information sets |

The historical and signed-outcome audits distinguish absent actions from recorded zero. Of the 912 non-Biological declarations, 223 predate the public Mission Assignments v2 coverage boundary. Among the 689 later records, the audit found 313 with no returned actions, one with unusable action dates, 51 not yet elapsed under its publication-lag screen and 324 elapsed, key-complete histories. Within those 324, there were 27 net zeros with documented action by the horizon and 297 positive totals. These are retrospective observability counts at the audit snapshot, not the 135-case held signed cohort in T2. A populated revised county population does not measure either exposure to the specific hazard or individual need. See [source and cohort crosswalk](tables/T1_T2_EVIDENCE.md).

**Table T3.** Selected model lineage and evidence status.

| Version and status | Validation scope | Archived finding |
| --- | --- | --- |
| [Frozen six-band router](https://github.com/leonmarienga/ML-thesis/blob/1ca331472ae68fd75a5570bc9270ee877fb7a61f/research/submission_review/SIX_BAND_METHODOLOGY.md) | Retrospective leave-fiscal-year-out archived replay | 830/912 archived routes correct (91.01%); same fixed routes used by all three dollar treatments. |
| [Original frozen amount stack](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/results/track_a/model_metrics.csv) | Retrospective leave-fiscal-year-out archived replay | USD 5.131M all-case MAE. Original medians in bands 1, 2 and 4, ExtraTrees in band 3, separate upper specialists. |
| [Accepted low-band overlays](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/results/track_a/model_metrics.csv) | Retrospective leave-fiscal-year-out archived replay | USD 5.128M all-case MAE. Only two lowest-band amount estimators replaced; predicted routes unchanged. |
| [Reported research-only mid-band overlay](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/results/track_a/model_metrics.csv) | Retrospective leave-fiscal-year-out archived replay | USD 5.015M all-case MAE. Later overlay changes only routed 50–<200M amounts relative to accepted low-band stack; not an accepted replacement. |
| [Target-blind metadata candidate](https://github.com/leonmarienga/ML-thesis/blob/2038178997ca47ef0ea5fb591c4519a1f288409c/research/followup_20261128/target_blind_router_v1/evidence/summary.json) | Metadata-only chronological six-origin, episode-purged trial | 273/376 fresh baseline, 274/376 candidate; exact held-label perturbation invariance across all six origins. |
| [Fixed 20× signed-amount candidate](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/weight_influence/results/metrics.csv) | Matched FY2019–23 elapsed cohort; earlier-only sourcing, maturity and episode gate | USD 27.95M vs USD 29.84M overall MAE; USD 291.80M vs USD 347.66M tail MAE. |
| [Legacy RL budget simulation](https://github.com/leonmarienga/ML-thesis/blob/1ca331472ae68fd75a5570bc9270ee877fb7a61f/research/submission_review/SIX_BAND_METHODOLOGY.md) | Seeded episodes from the same dataset used in fit/tune | Mean reward −191.87 DQN vs −319.58 ML-only; dollar MAE worsened (15.44M vs 14.30M USD). |
| [Simulated transport optimization](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/transport_pareto/results/preference_choices.csv) | Paired held synthetic worlds, see T9 | Capacity/stock/arrival-yield LP and recourse. |

See the [full model registry extract and verification](tables/model_gates/README.md).

*Table note.* Frozen Track A routed 830/912; four late rules used true obligations to gate held rows. All three historical amount treatments share that router. None of the reported scores alone validates an operational procedure. The matched forward and interval versions are also listed in the machine-readable extract and Tables T5 and T8.

### 3.4 Hazard linkage and simulation-informed transfer

Appendix H compares fixed-lead archived cyclone rainfall with a matched retrospective precipitation analysis on common land support. The evaluation anchor is used for scoring only; it is not a forecast input or proof of decision-time availability.

The primary flood audit compares event and prior-year seasonal changes in the same geographic windows. A pixel is included only if observed at all four dates, and windows must meet a common-observability threshold of 30%. The comparison uses area-weighted gains and losses, not just detected gains. Higher coverage thresholds and alternative controls test sensitivity; mixed processing editions are excluded from the primary comparison. Nearby independent gauge records or satellite observations provide local corroboration without certifying the full footprint.

The inland provenance pilot pairs one deterministic NWS river-stage forecast series with retrospective approved USGS observations at the Winooski River gauge in Montpelier, Vermont. Forecast issue and valid timestamps are separate, and only exact future valid-time pairs within a fixed July 9–13, 2023 UTC window are scored. The archived issue clock does not independently certify public dissemination for every row; the approved observation is a verification target, not a forecast-time predictor. The analysis neither interpolates missing observations nor fits a model. The separate Michigan Bar pilot checks [two archived CNRFC stage graphics and their contemporaneous RVFSJ bulletins](https://github.com/leonmarienga/ML-thesis/blob/2038178997ca47ef0ea5fb591c4519a1f288409c/research/followup_20261128/michigan_public_clock/REPORT.md). The printed forecast-posted times agree with the associated SHEF creation fields. The later WMO broadcast header supplies the conservative verification clock. The observations are approved USGS stage readings in feet at the same gauge, matched without interpolation to future forecast-valid hours. The 12.0-ft flood threshold comes from the charts in force for the 2022 event, not the 2026 revision. This verification scores the stage bulletin; it does not date the earlier QINE discharge files.

The rare-obligation study compares real-only, training-weighted, repeated and eligible generated-data alternatives using the same held cases. Where generation is feasible, donors are restricted to eligible earlier episodes, and training phases retain lineage. Copula and deep-generative fitting are withheld when the minimum independent support is absent. Separately, measured earthquake shaking and gauge-based coastal levels are physical endpoints for simulation-informed transfer. The coastal comparison uses verified hourly level minus predicted astronomical tide at the same station and in the same local mean-sea-level datum. Persistence, a real-data ridge model, a pressure-relaxation reference, a synthetic prior and a hybrid correction are compared at one and six hours. The storm, not the hourly row, is the unit of generalization.

![Figure F4. Provenance checks and limits for four physical evidence paths.](figures/F4-hazard-source-gates.svg)

**Figure F4.** A source match requires the same target quantity and appropriate spatial and temporal support. Archived stage bulletin times at Michigan Bar resolve a clock for those bulletins, not for the different QINE discharge product. Unresolved timing or collocation remains a limit rather than a negative measurement.

The physical-source supplement in Appendix E tests whether incident-time ordering is supported at the field and edition level. It distinguishes reconstructed observations from original issued versions and records unresolved timing explicitly. Its wildfire models use an archived growth endpoint; the cyclone audit scores provenance coverage, not skill.

### 3.5 Allocation, legacy reinforcement learning and research interface

Appendix G adds a separate post-dispatch sensitivity. Unlike the request-underreporting experiment in Appendix F, it holds the demand denominator and chosen shipments fixed and varies only modeled arrival yield. Neither experiment measures real disruptions.

The follow-up in Appendix F separates the requests visible to a simulated dispatcher from underlying need known only to the evaluator. It tests equal-volume reporting losses under unchanged logistics and, in a distinct three-zone experiment, evaluates lower service bounds whose validity depends on externally justified limits to missing need.

The transport experiment varies demand and uncertainty in eight hypothetical zones with five service classes. The optimized decisions share stock, storage and route constraints across two stages. A closed route remains in the outcome denominator even when it cannot be served. The stage-one recourse policy receives independent planning draws, not the realized second-stage scenario. Fixed policies prioritize total service, vulnerability, geographic coverage or a combination; the geographic floor reserves a share of the equal-fraction allocation feasible at that stage. Policies are evaluated on common held scenarios, with the least-served zone computed across all eight zones. The reported frontier contains policies not dominated among the tested settings; it is not a proof of optimality over all possible networks or policy classes.

The original Django study proposal described a phased dollar task with a planned pre-advice decision, a two-stage XGBoost recommendation adjusted by Clean DQN, and a post-advice decision. This motivates tracking changes after advice but is not evidence of deployment or participant behavior. The [design and data lineage](DESIGN_AND_DATA_LINEAGE.md) separates the proposal from the implementation and the later service tabletop.

The earlier reinforcement-learning notebook uses a different task: it applies one of six fixed multipliers to a base dollar recommendation and caps spending at the currently released balance. The state encodes the log-scaled recommendation and budget context. The reward penalizes log-dollar error relative to historical obligations, undersupply relative to that accounting reference, budget pressure and unused terminal funds. This is an archival comparison of sequential decision rules under a simulated budget, not an optimization of measured relief need. DQN, A2C, PPO, random, a fixed heuristic and the ML-only option are distinct comparators. The later transport simulation uses independently stipulated service demand instead.

The [offline decision-support viewer](decision_support_v2/README.md) presents the archived transportation policies and allows selection by preference and road regime. It also provides separate historical obligation and interval-coverage views and a matched synthetic comparison of the scripted rule, optimizer and veto policy. Reviewers can change the comparison direction and road regime; scenario-bootstrap intervals are shown only for the full 48-world matched comparison. The deterministic build and scripted interactions were verified. A headless Chromium walkthrough of the pinned offline file passed keyboard operation of the interval, road and comparator controls at desktop and narrow mobile widths, without page errors, horizontal overflow or HTTP requests. This does not establish screen-reader performance or user-study usability. See the [browser acceptance report](decision_support_v2/browser_qa/REPORT.md). The broader interface design keeps historical evidence and source status, uncertainty on the relevant obligation estimate, and simulated alternatives in distinct views. Human preferences select among feasible alternatives; the system is not authorized to act on an operational decision. Reproduction bundles preserve procedure, sample definitions, metrics, and unpromoted alternatives as part of the evidence.

An auxiliary staffing analysis used the National Interagency Coordination Center (NICC) Incident Management Situation Reports (IMSR). The endpoint was next calendar day's reported personnel assigned to active incidents for each of ten Geographic Area Coordination Centers, not unfilled requests, distribution outcomes or FEMA obligations. The discovery panel came from the date-labeled dataset of Nguyen et al. (2024); the separate, later-season comparison used exact official PDF links for 2022 and 2024. At each origin, persistence uses the previous count; the fixed challenger adds half of the difference between the previous two daily counts, floored at zero. Only three consecutive local report dates for the same region could contribute; missing rows were not set to zero. August through October was fixed in each year. The analysis averaged absolute errors equally across regions within each year and required a reduction of at least 5% in each season. The source manifest distinguishes nominal issue, observation and independently proven public availability. It does not certify the latter two for these personnel estimates.

![Figure F5. Separate paths for prototype review and selected-claim reproduction.](figures/F5-reviewer-replay-paths.svg)

**Figure F5.** Reviewers can inspect archived decisions in the application and verify selected results in a separate notebook. The notebook checks each pinned input before parsing and does not retrain or validate deployment. The prototype outputs simulated service, not observed delivery.

### 3.6 Historical funding architecture and static correction extension

The extension separates two outcomes of the architecture. Point estimation asks how close a dollar prediction is to the retrospective obligation proxy. Screening asks which declarations warrant review when a fixed number can be reviewed. Both reuse 376 held declarations from fiscal years 2019–2024; for each outer year models fit earlier cases after purging any episode shared with the held set. Candidate policies fit only on predictions produced inside that outer training window by earlier, similarly purged inner folds. A predicted band and a binary confidence indicator are allowed as control variables; the true held band and target are not. Using the true band is an evaluator-only diagnostic. These forward folds improve temporal separation but do not make the previously examined years independent of model development.

For screening the event label is `1[y ≥ $50 million]`, an administrative obligation threshold, not a severity or need label. The six-band probability mass above the cut is compared with two direct binary models at the same annual review quota. Each held annual roster is ranked within its own year. The primary quota is the ceiling of 10% of that roster; the assembled lists are not equivalent to a streaming implementation. For one-step correction the action changes a fitted amount without changing disaster outcomes. The negative reward is a static prediction loss, so every training action can be scored from an available training label. The sampled controller and full-information comparator share contexts and action sets; the relative/additive and dollar/log/asymmetric comparisons change only the declared study factors.

### 3.7 Hydrology comparison and dated road evidence

The hydrology comparison tests physical reconstruction separately from the estimation of FEMA obligations. The unit of transfer is a flood episode, not an hourly observation. The Louisiana development pilot used two connected gauges within one event. A later protocol locked one gauge and a 288-hour window in each of four other events before their model and observation values were opened. Exact NOAA National Water Model (NWM) v3 archive reach matches were joined to approved USGS instantaneous discharge at the same UTC hour, without rounding, interpolation or replacement gauges. Historical persistence used discharge from the same gauge 24 hours earlier. Both methods were scored on shared hours, with at least 80% coverage and at least one common hour on all twelve days. The analysis reports level mean absolute error (MAE), signed bias and hourly sampled-peak timing. The archive used retrospective meteorology; even the 24-hour lag uses subsequently approved observations. Neither is an as-issued comparison.

For the road case, publication date and reported or proposed effective date were retained separately. A plan can constrain a planning scenario but cannot turn a road into an eligible edge. A later statement can establish an earlier effective date for retrospective labeling but does not populate a decision-time record before publication. The offline prototype tests directional eligibility for a fictional standard truck or wide load under three sourced snapshots. Neither road notices nor model hydrographs supply delivery outcomes.

### 3.8 Same-gauge archived forecast diagnostic

A separate diagnostic compared archived California-Nevada River Forecast Center (CNRFC) deterministic and ensemble discharge at Saint Helena, California, with USGS station 11456000 (parameter 00060). The retrieval roster fixed three previously documented regional storms and two nominal valid leads, +24 and +48 hours from each 12 UTC cycle. The scoring protocol fixed the exact join keys, flow convention, exclusion rules and summaries before the scoring inputs were opened. Archived point code SHEC1 uses QINE, the export's flow field. Model values in thousands of cubic feet per second were converted to cubic feet per second before comparison. Only exact timestamp matches approved by USGS, without a supplied qualifier, entered both methods. No interpolation or gauge substitution was allowed. We summarized each episode's two absolute errors, then weighted the eligible episode means equally. The ensemble median was treated as a point prediction; the central 80% span was tallied descriptively. Object modification and nominal cycle times were recorded separately from verified first release, which was unavailable for these copies. No fitting or transfer into the funding model was attempted.

### 3.9 Observation-clock and limited-confirmation checks

To investigate whether a historical discharge baseline could be reconstructed at a forecast cutoff, we inspected two NCEI raw Hydrometeorological Automated Data System (HADS) data objects and their associated metadata for the already examined February 2024 Saint Helena episode. We kept the observation time, WMO heading, and storage metadata separate. The nomenclature and source metadata were checked before interpreting a quantity. A bulletin value does not prove the time at which a user could retrieve it.

A distinct synthetic decision experiment examined where to spend one available check when simultaneous routing opportunities have uncertain access. Its locked design used 20 equally weighted triples from six fictitious notice profiles, a false-dispatch loss three times the loss of a missed eligible slot, nominal check sensitivity and specificity 0.90, and no separate check cost. Any dispatch decision required modeled access probability above 0.75. We compared no check, a uniform random check, a check of the oldest notice, and a check chosen by the greatest marginal reduction in nominal expected decision loss. Separate evaluation regimes retained the policy decisions but weakened the check or made the assumed access priors overconfident. An independent calculation enumerated the eight joint access states in each round. The exercise intentionally omits actual field frequencies, delays, route correlations and dispatch outcomes.

### 3.10 Decision-time eligibility and uncertain single-dispatch arrivals

For an authenticity claim, eligibility at a decision cutoff requires separate evidence of edition receipt and compatibility of spatial support, units and datum. An issue label is used only for label-time sensitivity. In the synthetic allocation extension, uncertainty affects the received quantities rather than the shipment-side stock and capacity constraints. A shared exact scorer applies to all submitted plans. The primary outcome is the least-served positive-demand zone; the secondary outcome is weighted total delivery. Appendix L defines the scorer, prespecified comparison and unavailable world-known diagnostic. This one-dispatch setting is distinct from the legacy sequential budget experiment.

### 3.11 Observed forcing, mechanism mismatch and implementation evidence

A rainfall-response diagnostic at Eden at Sheepmount fixes winter training dates in 2007–10 and scores later archival dates without refitting. Forecast trajectories reset to the archived midnight discharge every day and use the subsequently observed rain; the estimand is reconstruction conditional on observed forcing. In a separate fictional experiment, the predictor's water budget and simulator mechanism are varied independently. Appendix M defines both designs. For anticipatory action, the framework preserves separate records for reported trigger eligibility, location choice, receipt time and activity execution.

## Chapter 4 Results

### Predictive performance and provenance

Track A reproduced 91.01% classification accuracy and a $5.015 million amount MAE for the reported overlay, with RMSE of $64.654 million and R² of 0.8868. This reconstruction preserves the separate $5.131 million original-stack and $5.128 million accepted two-low-specialist MAEs. The $5.015 million result is the later historical research overlay. The archived router correctly classified 666/699, 80/108, 62/82, 12/13, 5/5 and 5/5 actual cases from lowest to highest band (Figure F6). The two five-case counts do not establish tail reliability and are subject to the outcome-dependent gate.

![Figure F6. Frozen Track A routes and absolute-error concentration.](figures/F6-track-a.svg)

**Figure F6.** The matrix shows observed versus archived predicted funding bands for all 912 historical cases. The printed values are counts; shading is the fraction within each observed band. The right panel shows each band's contribution to absolute dollar error under the research-only overlay. Only five cases accounted for 73.88% of total absolute error, and all 23 cases at or above $50M accounted for 91.81%. Neither the high route agreement nor the dollar comparison is target-blind validation: four historical routing rules used observed amounts to decide eligibility.

**Table T4.** Overall absolute dollar error for the three archived amount stacks, each using the same frozen router.

| Archived amount stack | MAE (USD) | Interpretation |
| --- | ---: | --- |
| Original frozen stack | $5,131,359.54 | Historical reference |
| Two accepted low-band overlays | $5,127,644.08 | Historical specialist replacement |
| Research-only mid-band overlay | $5,014,819.01 | Exploratory historical comparison |

The last overlay acted on 13 predicted-band rows: absolute error improved in eight and worsened in five. Its $112,825.07 reduction in overall MAE reflects this fixed historical evaluation, not an independent prospective test. The amount overlay uses the archived predicted bands; the use of observed funding in its join checks is distinct from the upstream routing eligibility issue.

In the later 308-case interval comparison, dollar-residual intervals reached 91.23% overall coverage at nominal 90%, but missed all nine cases at or above $50 million. The fixed 20× signed-amount comparison is a distinct experiment: on 135 examined declarations its tail MAE was $291.80 million versus $347.66 million for real-only, and its overall MAE was $27.95 million versus $29.84 million. The paired interval for the tail change included zero. Omitting the largest eligible training episode reversed the overall advantage. A separate fixed alert threshold raised false alerts from 13 to 39. These data justify keeping the amount comparison for future independent evaluation, not promoting the threshold or the model.

### Matched forward comparison

The archived retrospective-metadata and verified-link ablations were scored on the same 376 FY2019–24 declarations. The first retained retrospective metadata; it is not the stricter metadata-only comparator or the fresh baseline from the target-blind trial below. The rolling-origin design separates earlier training from held events, but does not by itself certify every input at decision time.

**Table T5.** Exact funding-band hits on the matched forward cohort. The denominator is the number of declarations whose observed obligation falls in that band.

| Observed obligation band | Cases | Retrospective metadata hits | Verified-link hits |
| --- | ---: | ---: | ---: |
| $0 to <$100K | 266 | 160 | 185 |
| $100K to <$1M | 50 | 17 | 20 |
| $1M to <$50M | 47 | 13 | 16 |
| $50M to <$200M | 9 | 0 | 2 |
| $200M to <$500M | 1 | 1 | 0 |
| $500M or more | 3 | 1 | 1 |
| **All** | **376** | **192** | **224** |

Raw accuracy rose from 51.06% to 59.57%, with 25 of the 32 extra hits in the lowest band. Balanced accuracy averages the six band recalls without weighting them by sample size. It fell from 42.52% to 33.19%: losing the only correct classification in the $200M to <$500M band contributes −16.67 percentage points, while the other five bands together contribute +7.33 points before rounding. An always-low label would attain 70.74% raw accuracy but only 16.67% balanced accuracy, with no high-funding alerts. It is an illustration of class imbalance, not a deployable comparator.

![Figure F7. Matched forward band recalls and paired dollar MAE change.](figures/F7-matched-forward.svg)

**Figure F7.** Panel A shows exact-band recall and observed band sizes; the shaded band has one declaration. Panel B shows verified-link minus retrospective-metadata mean absolute error: +$13,131, with a 95% episode-bootstrap interval from −$14,818 to +$45,129 (325 event groups; 3,000 draws). The interval spans zero. The higher raw accuracy does not establish a reliable monetary gain.

Collapsing the archived bands to a $50M-or-more alert changes the question from exact-band classification to identifying high obligations. Retrospective metadata detected 8 of 13 and falsely flagged 36 of 363 lower-obligation declarations. Verified links detected 6 of 13 and falsely flagged 32 of 363. These are descriptive counts at the existing boundary, not an independent evaluation of an alerting threshold. Do not compare them as if they were the fresh target-blind trial or the frozen Track A score.

### Target-blind routing replacement trial

A pre-specified experimental replacement used only archived declaration metadata and past-only fitting in six fiscal-year origins, with episode separation and a gate based on the baseline **predicted** band, not the observed amount. Reassigning or permuting the held labels left both models' predictions and probabilities unchanged in every origin. Across 376 previously examined declarations (325 source-connected groups), the fresh baseline correctly routed 273; the candidate correctly routed 274. The paired macro-F1 difference was +0.0054 (95% episode bootstrap interval 0.0000 to +0.0169). Three decisions changed across two episode groups, so the candidate did not meet its predefined support and precision gate. Both models missed all four cases at or above $200M. This is evidence for an outcome-blind construction, not evidence of an improvement, a numerical alternative to frozen Track A, or a certified operational model. [Fixed protocol and result](https://github.com/leonmarienga/ML-thesis/blob/6bd74e7dceaf339df2b9f911141a8a7281428d5f/research/followup_20261128/target_blind_router_v1/evidence/summary.json).

### Historical funding architecture and static correction extension

**Table T19.** Matched historical funding studies on 376 held declarations with earlier-year, episode-purged training, with no learned component using the held target. The known-band row is evaluator-only.

| Analysis | Main comparison | Interpretation boundary |
| --- | --- | --- |
| Original forward-adapted specialist anchor | $32.179M routed MAE versus $12.063M with held true bands | True-band assignment is an oracle diagnostic, not a deployable gain. |
| Matched band-count comparison | Fixed-three/four/six/eight MAE $30.118M/$30.689M/$88.095M/$86.683M; fold-derived six $20.583M; global hurdle $19.508M | The fixed-six model is a common-recipe sensitivity arm, not the historical selected router. |
| Matched ≥$50M screening | At 40 reviews each, binary logistic, binary Extra Trees and fixed six detected the same 11 of 13, each with 29 false alerts | Neither a prospective operating point nor evidence of population equivalence. |
| Matched retrospective physical add-on | Values plus flags vs flags alone: −$1,916 pooled uncorrected MAE (97.5% descriptive interval −$10,837 to +$6,944) | 49 declarations with any linked field; no verified availability clock, no supported gain. |
| Static correction sensitivity | Sampled controller loss was higher in all six matched primary reward/action cells; five adjusted historical intervals excluded zero | Specific to the candidate amounts, fixed data and one-step decision. |

See [Appendix I](#appendix-i-funding-research-evidence-map) for the locked protocols and exact reproduction artifacts.

### Physical observations and synthetic experiments

In the eight-storm case series in Appendix H, archived HRRR second-day rainfall had a mean absolute error of 39.14 mm versus 80.24 mm when the earlier same-run forecast amount was repeated. Ian was the exception. This scoped comparison does not promote a funding feature.

The flood audit retained 44 primary windows over 27 disasters after common-observability screening. Net event-minus-control change was −0.0571 km² per 100 observable km², with median paired disaster difference of zero. The local sensor overlap in two Minnesota windows supports site-specific corroboration, not a regional footprint or proof that the observed water caused a particular funding outcome.

The inland pilot retrieved 110 forecast rows from ten issues. Fifty-seven future rows matched approved USGS stage exactly in time; the remaining 53 valid times were outside the fixed evaluation window. The July 10 15:08 UTC issue forecast 19.8 ft at July 11 06:00 UTC, when the approved observation was 20.33 ft. Across 384 timestamp matches between the archived observation feed and the approved gauge series, values agreed exactly in 233 cases. The latter series was therefore retained as the retrospective verification source. The pilot demonstrates linkage at one site and one event. Overlapping forecast cycles do not increase the number of independent episodes, and forecast skill relative to an operational baseline was not evaluated.

At Michigan Bar, each of two morning bulletins provided 115 exact future matches. The Dec 28, 2022 17:13 UTC bulletin preceded the first recorded 12.0-ft crossing on Dec 31 at 09:00 UTC by 63 h 47 min. It predicted the crossing 14 hours late and a peak of 13.0 ft versus 16.6 ft on the observed hourly comparison grid. The Dec 31 17:00 UTC bulletin came eight hours after crossing. It forecast a 17.5-ft peak and had an MAE of 0.639 ft, compared with 1.258 ft for the earlier issue across a different verification window. These values illustrate different information sets over the same episode, not improved early forecast skill or generalization. The bulletin clocks do not resolve the publication time of the separate flow archive.

The monetary augmentation study found at most two admissible earlier donor episodes in any compatible stratum; no novel generator established a measurable transfer gain. The coastal panel, by contrast, supplies 1,723 matched water-level and tide hours across eight earlier and four held storms. At six hours, real-only ridge obtained an MAE of 0.2212 m, the hybrid 0.2229 m and persistence 0.2251 m. The real-only advantage over persistence was uncertain, and persistence led in the sensitivity analysis that excluded all flagged observations. The simplified physical prior did not justify adoption. Four held storms and unresolved real-time publication clocks also constrain interpretation of the estimates. A subsequent source audit found that a public North Atlantic map provides maxima across storms rather than the storm-by-site panel needed for transfer, while the documented tide-inclusive model export could not be retrieved. A separate Bay of Bengal modeled archive was retrieved and verified at the file-header level (283 simulated storms and 28 stations), but it does not supply independently held observations or match the North Atlantic domain. No new transfer model was fitted. The subsequent ADCIRC+SWAN extraction-point audit screened two NOAA gauges for Irma: the nearest archived points were about 1.64 km and 4.03 km away, and neither station had a point within 1 km. The archive does not expose the native mesh connectivity, bathymetry or model wet/dry mask. A local representativeness match was not established, so no water-level model was scored or transferred. This is a suitability screen, not a finding about simulator skill.

**Table T6.** Authentic timing and measurement checks, with the modeled coastal screen shown for contrast. Exact clock evidence is specific to the named product. See the [full source table and immutable pins](tables/physical_timing/T6_AUTHENTIC_PHYSICAL_TIMING.md).

| Evidence | Audited finding | What remains unverified |
| --- | --- | --- |
| Montpelier stage | 57 of 110 forecast rows matched approved gauge stage, one episode. | Public dissemination for the full series, or general forecast skill. |
| Michigan Bar stage | Posted-time and bulletin reconstruction: 115 future hours per issue. On 43 identical valid hours, earlier vs later MAE was 1.637 vs 0.646 ft. | Across-event skill or a lead-adjusted gain. The later issue followed the first crossing. |
| Michigan Bar QINE discharge | 106 forecast instances after file Last-Modified, 55 distinct valid hours. | First public release. The stage clock does not date this product. |
| Three-event public-stage gate | 0/24 matched eligible public vintages, with the 29 stage bulletins classified as RFC guidance. | This does not prove no public forecast was issued. |
| Separate RFC guidance freeze | 11 locked targets at 24 to <30 h. Strong dated local-stage reference evidence in Jackson and Asheville; Wheeling unresolved. | No locked gauge values were opened or scored; no primary three-event result. |
| ADCIRC+SWAN Irma | No eligible gauge comparison: model sampling location, wet connection and stage reference not jointly established. | This is a collocation screen, not a hindcast accuracy test. |

**Table T7.** Selected synthetic transfer and catastrophic-label research gates. See the [full table of 14 evidence outcomes](tables/model_gates/T3_T7_MANUSCRIPT_BLOCKS.md), including diagnostic and unscored gates.

| Study | Disposition | Evidence |
| --- | --- | --- |
| [Monetary generative support](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/augmentation/results/support.csv) | No fit: support gate closed | At most 2 earlier compatible episodes. This study prespecified minima of 8 for the copula and 100 for CTGAN. |
| [SMOTE-family and downweighted hybrid](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/augmentation/results/intervals.csv) | Evaluated: no material novel gain | 0/13 tail cases covered at nominal 80% and 90% in every configuration; no novel generator improved the joint endpoints. |
| [USACE synthetic flood property-loss pilot](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/augmentation/results/physics_impact_pilot.csv) | Feasibility only | All 21 modeled scenarios explicitly mark obligations unassigned; none is a training label. |
| [Fixed 20× signed 36-month obligations (Batch 13)](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/weight_influence/results/metrics.csv) | Exploratory: not promoted | Tail MAE 347.66M → 291.80M USD, Δ −55.86M (95% CI −143.28M to +2.50M); 11/11 detections and 39 false alerts vs 8/11 and 13. |
| [Signed action maturity, legacy ledger and decision-time documentary gates](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/horizons/results/past_only_support.csv) | No new comparable labels | 0–2 prior ≥500M episodes per mature origin; zero eligible new legacy labels; zero eligible rare T+72 origins. |
| [Physics-derived PGA hybrid](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/earthquake/results/pga_metrics.csv) | Auxiliary: below gate | Equal-event log-PGA MAE 0.5383 → 0.5216; episodic CI includes zero. |
| [Seasonal simulated duration mixture (DOE-417)](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/disturbance_duration/results/scores.csv) | Auxiliary: below practical gate | 24-hour Brier 0.25131 → 0.24729; 1.60% relative gain vs required 5%. |
| [Synthetic Markov county-outage trajectories](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/sustained_outage/results/scores.csv) | Evaluated: no gain | Brier 0.18641 → 0.18661; paired interval includes zero. |
| [Synthetic pressure/wind prior and real ridge](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/coastal_transfer/results/verified/contrasts.csv) | Evaluated: no synthetic gain | Six-hour storm-mean MAE (m): real Ridge 0.2212, hybrid 0.2229, persistence 0.2251. |

*Table note.* A blocked fit supplies feasibility evidence, not an accuracy score. Reported physical endpoints and simulated damage do not supply historic FEMA funding labels. Previously examined signed obligations cannot establish independent gains; the fixed 20× candidate is archived, not accepted.

### Retrospective interval coverage and width

**Table T8.** Inclusive coverage and median interval width on the same 308 FY2020–24 declarations. Observed amounts define the $50M+ group after evaluation.

| Nominal | Archived pipeline | All covered | Below $50M | $50M+ | All width, median | $50M+ width, median |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 80% | Nested metadata, dollar residual | 260/308 | 260/299 | 0/9 | $0.749M | $0.901M |
| 80% | Fixed-split CQR | 275/308 | 270/299 | 5/9 | $0.167M | $377.523M |
| 90% | Nested metadata, dollar residual | 281/308 | 281/299 | 0/9 | $4.283M | $4.436M |
| 90% | Fixed-split CQR | 293/308 | 286/299 | 7/9 | $0.717M | $2.155B |

![Figure F8. Coverage and width of archived uncertainty intervals.](figures/F8-matched-intervals.svg)

**Figure F8.** Coverage counts and interval width for the same historical cases; width uses a logarithmic scale to retain the upper group's wide intervals. The two CQR misses and all nine residual-method misses in the nominal-90% upper group exceeded the upper bound. The CQR count is 7/9 by its archived endpoint and by-band tables, rather than the 6/9 stated in an older narrative. This comparison does not isolate an algorithm effect: the pipelines used different models and calibration histories. Nine upper cases are insufficient for a reliable group guarantee. See the [matched uncertainty evidence](figures/uncertainty/REPORT.md).

The nested metadata dollar-residual intervals at nominal 90% covered 281 of 308 cases, but none of the nine cases at or above $50M. An audit found that the existing review flag marked seven of those nine misses and 159 of the 308 cases overall. Review does not turn an interval miss into coverage; the two unflagged extreme failures matter. The audited cohort does not support another cutoff search without a genuinely independent evaluation sample. [Uncertainty audit](https://github.com/leonmarienga/ML-thesis/blob/6bd74e7dceaf339df2b9f911141a8a7281428d5f/research/followup_20261128/uncertainty_audit/REPORT.md).

### Legacy sequential budget simulation

The tuned clean DQN achieved mean reward −191.87 versus −319.58 for ML-only in 30 seeded, nominally 200-scenario episodes, but mean dollar error worsened from $14.30M to $15.44M. All evaluated methods were hard-clipped by the available budget; no overspend is not a DQN-specific gain. The policy comparisons used episode draws from the same underlying dataset used to train and tune those policies, so variation in simulation order does not establish transfer to independent disasters. These findings do not measure humanitarian needs met.

### Simulated allocation

In Appendix G, the mean least-zone coverage of the max-min policy fell from 40.30% to 30.80% at a modeled 25% relative loss of arrival yield in the three highest-vulnerability zones. Average policy rankings were unchanged. The within-world reversals are exploratory and use the same synthetic worlds.

Appendix F shows that incomplete reports can reverse apparent improvements: the locked 25% undercount example lost 12.82 points on the underlying least-served measure while gaining 0.35 points on the reported-request measure. A separate bounded-need fixture passed its conditional mathematical guarantee when ceilings held, not when assumptions were violated.

The replay evaluated 89 settings on 48 common synthetic scenarios and returned 46 nondominated settings across total, high-vulnerability and minimum-zone service. The four fixed preference profiles selected different settings from that frontier (Table T9). Their objectives use the mean of the corresponding scenario service fractions, not dollars or a count of households. In particular, the option that served 75.40% of high-vulnerability demand averaged only 8.15% in the least-served zone; the max-min option lifted that minimum to 40.30% with lower high-vulnerability coverage. The balanced profile represents one stated weighting of priorities, not a universal recommendation.

Table T9. Simulated preference choices. Weights are on total, high-vulnerability and least-served-zone coverage; all service values are means across the 48 scenarios. Letters identify marked settings in Figure F9.

| Marker and illustrative preference | Weights | Policy and feasible floor | Total | High vulnerability | Least-served zone |
| --- | --- | --- | ---: | ---: | ---: |
| A · Total service | 1.00 / 0.00 / 0.00 | Efficiency · 0% | 48.90% | 49.36% | 22.89% |
| B · Vulnerability priority | 0.25 / 0.65 / 0.10 | Vulnerability · 0% | 47.63% | 75.40% | 8.15% |
| C · Minimum coverage priority | 0.20 / 0.20 / 0.60 | Max-min · 0% | 48.14% | 48.41% | 40.30% |
| D · Balanced | 0.40 / 0.30 / 0.30 | Vulnerability · 60% | 47.17% | 68.77% | 22.42% |

![Simulated transport trade-offs and the feasible floor under different road regimes](figures/F9-simulated-transport.svg)

Figure F9. Policy settings projected onto two of the three coverage objectives, with frontier status based on all three. The right panel compares the simulated vulnerability rule's mean minimum-zone coverage at zero and full feasible floor by realized road regime; n counts cases, and pp denotes percentage points. See [source checks and build](figures/transport/REPORT.md).

Increasing that rule's floor from zero to 100% of the feasible equal-fraction reference increased minimum-zone service by 23.83 percentage points (paired 95% interval 19.73 to 28.15), reduced service in high-vulnerability zones by 19.38 points and reduced total service by 1.42 points. The corresponding differences in mean minimum-zone coverage were about 9.1 points under closures, 23.3 under delay and 39.2 under normal transport. Reserving service alone offered much less protection when physical access was lost in this simulated network. The offline prototype reproduces the four archived preference choices and lets a reviewer compare all 89 settings across road regimes. Automated tests exercised the embedded interaction logic; this is not a usability study with decision-makers.

### Matched scripted policy experiment

A separate three-arm governance fixture used 48 previously unused synthetic scenario seeds. It compared a scripted proportional rule, an optimizer, and that optimizer with a scripted review veto and fallback. Relative to optimizer-only, the veto raised least-served-zone coverage by 25.03 percentage points (scenario bootstrap interval +20.48 to +29.54), while reducing total coverage by 8.83 points and high-vulnerability coverage by 35.71 points. All 288 scored dispatches were feasible. This establishes a trade-off under fixed rules, not human decision behavior or real relief outcomes. The optimizer is not a demonstrated predictive AI system; the scripted rule and veto cannot stand in for participants. A real three-arm study would require prior institutional approvals and independent outcome measurement. [Protocol and result](https://github.com/leonmarienga/ML-thesis/blob/6bd74e7dceaf339df2b9f911141a8a7281428d5f/research/followup_20261128/policy_veto_fixture/REPORT.md).

![Offline viewer under simulated road closure: a scripted veto gains 9.06 percentage points in the least-served zone but lowers overall and high-vulnerability service.](figures/prototype/F10-offline-decision-viewer.png)

**Figure F10.** Actual offline viewer after selecting Linear optimization as comparator and Closure as road condition, on 15 matched simulated worlds from the separate scripted-veto fixture. The veto gained 9.06 percentage points in the least-served zone, while total and high-vulnerability service fell by 5.24 and 21.71 points. No subgroup intervals were estimated; the displayed gaps use unrounded means. The image shows a verified interface state, not human behavior or actual delivery effects. See the [capture and replay record](figures/prototype/README.md).

### Auxiliary wildfire staffing comparison

**Table T12.** Equal-region mean absolute error (MAE) for next day's *reported assigned personnel*. The pagination sensitivity uses the already examined 2022 season and is not a further independent test.

| Evidence set | Region-days / 920 | Persistence MAE | Damped trend MAE | MAE reduction |
| --- | ---: | ---: | ---: | ---: |
| Discovery, 2020 | 920 | 152.87 | 136.35 | 10.81% |
| Discovery, 2021 | 790 | 102.75 | 95.25 | 7.30% |
| Later seasons, 2022 | 550 | 107.16 | 97.40 | 9.11% |
| Later seasons, 2024 | 920 | 131.79 | 114.51 | 13.11% |
| Pagination sensitivity, 2022 | 710 | 98.46 | 92.56 | 6.00% |

The fixed trend crossed the 5% threshold on the matched historical days in both later seasons. It improved six of ten regions in 2022 and nine of ten in 2024; errors are not independent across days or regions. Of 188 planned report dates, 183 exact URLs resolved to PDFs. In 2022, 14 linked documents carried the required table on page 2 rather than page 1, five failed the national-versus-regional sum check, and five had no indexed link. The separate sensitivity admitted 12 of the 14 page-2 tables after both extraction methods agreed and left both remaining page-2 dates and the five sum discrepancies excluded. On its 160 newly paired cases in 2022, the trend was worse than persistence by 7.34 personnel MAE. The expanded 2022 reduction remained above 5% but was smaller than the original 9.11%; 2024 was unchanged. See the [discovery panel](https://github.com/leonmarienga/ML-thesis/tree/3b46f9d1514bb7c13776bc844bf7bb5c14c2d50b/research/followup_20261128/wildfire_imsr_personnel), [later-season evidence](https://github.com/leonmarienga/ML-thesis/tree/c48eb035ba31e79234f57a76d53d5765cf23b50c/research/followup_20261128/wildfire_imsr_validation) and [pagination sensitivity](https://github.com/leonmarienga/ML-thesis/tree/f381ddc33071aa26dbf253be09429fa088c7374a/research/followup_20261128/wildfire_imsr_page_sensitivity).

The archived-growth and as-issued cyclone comparisons in Appendix E do not support adding these sources to the validated funding or allocation framework. The former found no qualifying gain from the synthetic radial prior; the latter found only partial support for archived edition timing.

### 4.7 Physical reconstruction and the road eligibility demonstrator

At both Louisiana gauges, retrospective NWM had lower level MAE than 24-hour persistence (1,051.24 versus 1,065.53 m³/s at Denham Springs; 140.01 versus 242.59 m³/s at Olive Branch). Its sampled peaks came 23 and 12 hours early, respectively. The four additional event windows gave mixed results (Table T20). At Downingtown, the simulated peak occurred only one hour early but reached 189.99 m³/s compared with 421.92 m³/s in the matched samples. Kentucky met the minimum share of hourly rows (231 of 288) but failed the common-day rule because July 29 lacked a match. Damage to the gauge was documented; the missing peak was not imputed.

**Table T20.** Retrospective NOAA model and 24-hour persistence on common hourly support. Timing errors are signed relative to the sampled gauge peak. These are episode-level diagnostics, not an inferential pooled test.

| Episode and fixed station | Hours; days | NWM MAE (m³/s) | Persistence MAE (m³/s) | NWM peak error |
| --- | ---: | ---: | ---: | ---: |
| 2013 Colorado, Fort Morgan | 282; 12 | 344.17 | 184.79 | −24 h |
| 2019 Arkansas River, Muskogee | 285; 12 | 4,873.53 | 1,502.68 | +122 h |
| 2021 Ida, Downingtown | 288; 12 | 7.69 | 16.33 | −1 h |
| 2022 Eastern Kentucky, Whitesburg | 231; 11 | Not scored | Not scored | Not scored |

A separate metadata-only audit verified one generation-pinned Whitesburg +12-hour archived short-range object. Its native tag was v2.2, the exact reach was 454926, and the stored reference, modification and valid clocks were 00:00, 01:45:14 and 12:00 UTC on July 28, 2022. No discharge values were evaluated for that object. Storage time is not first user availability or proof of gauge assimilation status.

The I-40 prototype represented closure, standard-truck-only eligibility among the modeled classes, and a subsequent reclosure in both directions. At 1000 × 900 and 390 × 844, real offline Chromium runs verified all 24 control combinations at each size, keyboard navigation and disclosure, no page errors or outbound HTTP attempts, and unchanged score and veto displays from the original viewer. This is a functional test, not participant usability validation or proof of better logistics.

### 4.8 Archived Saint Helena point errors and ensemble spread

All six exact observation hours met the recorded eligibility rule. Deterministic discharge had lower absolute error than the ensemble median at every hour, but both underestimated discharge at every hour. Five of six approved values fell within the central 80% span. Table T21 reports errors without combining them with the NWM comparison, which used different cases, a different product and m³/s.

**Table T21.** Point MAE (cfs) and empirical inclusion in the central 80% ensemble span on the fixed Saint Helena sample. The two-hour summaries are equally weighted across episodes.

| Nominal cycle (12 UTC) | Valid hours | Deterministic MAE | Ensemble median MAE | Inside span |
| --- | ---: | ---: | ---: | ---: |
| February 26, 2019 | 2 | 1,134.51 | 1,926.75 | 1/2 |
| January 9, 2023 | 2 | 64.45 | 105.41 | 2/2 |
| February 4, 2024 | 2 | 419.02 | 544.83 | 2/2 |
| All episodes | 6 | 539.33 | 859.00 | 5/6 |
| Fixed 2023/24 subset | 4 | 241.73 | 325.12 | 4/4 |

Both 2019 archive objects were modified after both observation times; even the earlier 2023/24 modification times do not prove when those forecasts were available. An independent decimal-arithmetic replay checked the six values against the same nine pinned input objects. This establishes calculation provenance, not independent forecast validation.

### 4.9 Observation clocks and when checking fails to help

NCEI's paired daily objects retained 192 quarter-hour stage observations for February 3–4. Every stage heading lagged its observation by two to four minutes. The latest observation passing the February 4 12:00 UTC cutoff by heading was at 11:45 under an 11:48 heading, but no recipient's access was authenticated. The messages contain no same-site discharge and therefore do not support a vintage-matched discharge baseline at that cutoff.

In the synthetic study, targeting the check was best under the nominal assumptions and remained best in the specified prior-shift regime. With degraded check quality, each check policy lost to no check. The targeted check missed fewer eligible slots than no check in that regime (0.5832 versus 0.9400 per round) but falsely dispatched more often (0.1548 versus 0.0250). The reversal depends on the modeled relative cost. The independently enumerated result agreed exactly for all 240 method-by-round rows.

**Table T22.** Expected loss per three-route round under four fixed policies. Check quality and access priors vary only at evaluation time.

| Evaluation regime | No check | Random check | Oldest notice | Targeted check |
| --- | ---: | ---: | ---: | ---: |
| Matched assumptions | 1.0150 | 0.8343 | 0.9766 | 0.6086 |
| Degraded check quality (0.65) | 1.0150 | 1.1202 | 1.0856 | 1.0476 |
| Overconfident notice priors | 0.9000 | 0.7393 | 0.8976 | 0.6436 |

### 4.10 Provenance checks and the cost of optimizing one allocation objective

The Florence edition check, the Saint Helena stage records and the Garissa geometry audit exposed different gaps: an edition appeared eligible by physical time before its issue label, same-gauge archived and approved values differed, and original vector files did not support a direct exposure estimate. None establishes verified first receipt or a new score for forward prediction. Appendix L gives the evidence chain.

On 24 fictional packets, direct expected-minimum optimization improved expected least-zone service relative to mean-arrival substitution in six packets and tied it in 18, but average worst-world coverage fell from 11.07% to 9.38%. The ambiguity-aware rule also lost in all 24 packets when the true delay probability was outside its declared uncertainty interval. Table L1 shows how the objective changes the interpretation of the same modeled decision.

### 4.11 Conditional response gains and the gap between activation and delivery

At Sheepmount, the two observed-rain models lowered Desmond whole-trajectory error by 19.3% and 15.2% relative to dry recession, but missed the 5 December within-day peak magnitude by 1.284 and 1.405 mm/h. In the separate fictional study, constrained fits helped the saturating mechanism but lost in both two-store scenarios in all ten repetitions. The Salima operations report documents a separate implementation constraint: the selected district had a reported trigger, but no planned household cash transfers were completed. Appendix M traces these results.

## Chapter 5 Discussion and limitations

The rainfall case series illustrates why a physical-source result and an operational result must remain separate. It compares two archived precipitation quantities on retrospective footprints, not what was available to responders or what rainfall implied for supply allocation.

Appendix G does not show that closure regimes are more resilient. In those worlds, some zones already receive little or no modeled service, leaving less service that can be lost.

For RQ4, comparing service floors requires knowing which need enters the denominator. Reporting-only fractions can be optimistic when inaccessible places are less able to report. Bounds can help distinguish such optimism from guaranteed modeled coverage, but only if need ceilings and dispatch-to-delivery assumptions are credible; neither was empirically established here.

The main contribution is not a single best model. It is a traceable research design that identifies what different evidence sources allow the researcher to claim. The forensic reconstruction verifies the archived prediction count. Outcome-dependent eligibility, later-year training in the historical LFYO design, and uncertified feature vintages each rule out using 91.01% as evidence of what the system could have predicted without knowing later outcomes. The forward studies show why a new feature can improve a frequency-weighted measure while worsening equity of recall across classes. The physical studies show why observed stage, inundation footprint and financial obligation need independently defensible provenance. The allocation comparisons show what happens when a preference is changed under explicit assumptions; they do not establish a policy's effect in an actual disaster.

Against RQ1, the archived benchmark reproduced, but the target-blind replacement and the verified-link ablations cannot justify operational promotion. For RQ2, the physical pilots demonstrate credible acquisition and timing checks on specific events; the synthetic and weighted candidates have not demonstrated independent improvement. For RQ3, overall coverage hid extreme misses. Wider quantile intervals recovered more of the nine tail cases, but at materially greater width. For RQ4, the Pareto and veto simulations show the costs of protecting least-served zones, with route closure constraining what any preference can achieve. For RQ5, the offline viewer demonstrates separate evidence and policy review on tested fixtures; it does not measure how participants make decisions.

Several limitations affect the empirical conclusions. Historical records cannot certify the exact version of many inputs at the decision clock, while action-history coverage and target maturation shrink the comparable monetary sample. The lack of support is most serious at the high end. Repeated use of the same historical evaluation population means exploratory diagnostics must not be used to select policy and then reported as independent confirmation. Even in the physical studies, multiple sensor hours do not replace independent storms, and products can share upstream inputs. The simulation has one depot, assumed route and handling capacities, and survey-informed demand rather than contemporaneous service requests and delivery records. Its rules make policy trade-offs interpretable, but translation to a different network, jurisdiction or hazard requires new validation.

A sensible research-to-practice path starts with data provenance and a retrospective evaluation that reproduces independently, then proceeds to a predeclared time-valid comparison on unexamined episodes. Actual relief recommendations require observations of need, fulfillment and constraints that are independent of the financial endpoint, and any participant or field evaluation must follow the institution's ethical review process. No synthetic monetary record can substitute for those requirements. Conversely, withholding operational claims does not invalidate the value of the benchmark, audit or policy prototype.

The staffing comparison adds empirical evidence for a narrow, distinct administrative endpoint. It does not change the frozen historical funding benchmark, improve catastrophic-obligation calibration or validate the allocation optimizer. Uneven report availability limits the later-season comparison, and the 2022 pagination sensitivity shows that extraction rules materially affect the measured benefit. Before field use, evaluate the same forecasting rule in new seasons using verified issued versions and observation times. Unfilled orders, unmet need and actual delivery must be measured separately before an allocation policy can be evaluated.

The follow-up shows why chronological splitting must be paired with an as-of source-data gate. In the wildfire archive, dated past rows can carry quantities from a later mapped restart; in the cyclone archive, an edition corrected later can retain the nominal time of the original. Retrospective ordering of rows, even with separate fires or storms, is insufficient to remove either failure mode.

### Amount estimation and review are distinct

The historical benchmark is useful for documenting lineage, not for claiming prospective performance. In the forward sensitivity analysis, finer bands were not sufficient for better pooled dollar predictions: the observed advantage of the known-band oracle is not accessible to a router at prediction time. At a common review workload, direct binary models recovered the same historical positives as the fixed-six risk score. The simplest defensible research design can therefore keep risk screening and monetary estimation separate rather than require one architecture to serve both ends. A future prospective study would need a fixed clock, verifiable outcome vintages, independent catastrophe episodes and explicit costs or workload constraints before choosing an alert rule.

### 5.1 What changed when we checked timing and transfer

The initial Louisiana MAE result did not transfer consistently to other floods. Lower pointwise loss and near-correct peak timing can coexist with severe peak underestimation. Only three of the four further events were scored, and those purposively chosen events do not prove exclusion from NOAA's model calibration or support population-level inference. These results motivate separate targets for timing and magnitude, independently locked development and test episodes, and authenticated observational and product vintages before a prospective claim.

The I-40 record shows why even an agency-issued plan is not a measured transition. NCDOT estimated a January 1, 2025 reopening in its November 5, 2024 notice. After another slope failure, its December 20 notice superseded the estimate and described the corridor as closed. On February 11, 2025, the road was still reported closed alongside a new March 1 target. The February 11 plan mentioned 40 mph signs; its February 26 successor communicated a 35 mph limit for the North Carolina side. The June 3 notice confirms that the temporary lanes opened March 1 but cannot be backdated for an as-of March 1 replay. For example, a February 12 retrospective reconstruction of reported knowledge should retain the reported closure alongside the proposed March opening. A timestamped release or first receipt cannot be inferred from the date fields alone. The June closure also shows why access should not be assumed to improve monotonically. None of these states identifies capacity, travel time, aid delivery or unmet need.

### 5.2 What the archived forecast comparison reproduces

The result shows a point-error disadvantage for the ensemble median in six selected storm hours, not for the full probabilistic product. A central span can include a gauge value even when its center underestimates flow. The inclusion count is not evidence of calibration, and the common forecast provider and prior knowledge of storm summaries preclude a claim of blind validation. The retrospective NWM results and the CNRFC archive address different questions and should not be pooled. A prospective study would require independently selected episodes, original issue and receipt evidence, operational observation vintages at the forecast cutoff, and a proper probabilistic score. Current HEFS guidance distinguishes regulated hourly 30-day exports from daily 365-day exports that omit regulation effects; this prevents treating those products as interchangeable but does not independently establish the historical processing or release time of a particular file.

Computational precision also limits a reproducibility claim. Two targeted replays resolved numerical drift under the original NumPy CPU feature mask without changing the declared comparison rules. That evidence supports reproduction of the affected objects, not fresh independent predictive validation. The exact delivered review ZIP also passed a clean reader-side audit, but its six funding notebook cells replay archived results from separately staged evidence. Neither check is a clean retraining of all thesis models.

The HADS audit makes the timing problem more specific: a station message can support event-time and heading-time reconstruction without supplying the forecast target quantity or consumer receipt. A stage-to-discharge conversion would require a rating curve of known vintage and matching datum. The synthetic check experiment illustrates a different limitation: when a signal is less reliable than the controller assumes, it may encourage decisions that perform worse than making no check at all. This favors reporting misses and false decisions separately and examining how observation quality enters a policy. It does not establish an operational threshold or show that a route should be used or avoided.

### 5.3 Eligibility and objective choice

A record's timestamp, issuer and apparent geographic overlap are not interchangeable with documented availability and compatible measurement support. These distinctions explain why the newest physical evidence strengthens the screening protocol but does not independently validate funding prediction. Similarly, the modeled gain in expected service does not establish better adverse-world coverage. The decision support interface should make the chosen objective and its uncertainty assumptions inspectable. The shared scorer has been verified on fictional plans; no equivalent three-arm participant workflow was evaluated.

### 5.4 What a physical constraint or trigger can establish

A model can satisfy a conservation constraint with respect to its stated budget and still predict poorly if it omits a store or an inflow. Likewise, a reported trigger and district choice cannot certify that an implementing partner had enough time, registration, funds or stock to deliver a service. The three evidence types in Appendix M are complementary diagnostics, not a pooled validation. The prospective participant comparison still requires compatible second-look conditions and session-level assignment, not repeated packet observations counted as independent people.

## Chapter 6 Conclusion

The archived rainfall comparison supports further physical verification against stronger baselines. Its scope does not extend to hydraulic response, forecast availability to decision-makers, or the prediction of obligations.

The allocation evaluation must distinguish planned shipments from modeled service within the decision horizon. The fixed-dispatch sensitivity did not test adaptive logistics or validate availability, usable receipt, or service with actual records.

The allocation follow-up identifies a condition for interpreting simulated minimum service: reported requests alone cannot certify a positive floor when missing need has no verified finite bound.

This thesis establishes that an AI-assisted relief research framework can keep historical obligations, physical evidence, uncertainty, humanitarian demand and simulated allocation outcomes distinguishable and reproducible. The historical benchmark was recovered and the comparative evidence shows when not to promote apparent improvements. No evaluated forward or simulation-informed design demonstrates sufficient independent validity for operational funding or humanitarian allocation. The strongest defensible result is a research framework that separates the evidence needed to make predictions from the evidence and priorities needed to make decisions. Future research should test a small number of prespecified models on independent, mature signed records; assess physical transfer against untouched observations; and validate service decisions with actual request, dispatch and fulfillment records. The FY2025 reservation remains unopened. The inland gauge pilot demonstrates timestamp-matched retrospective verification, but does not remove the requirements for independent episodes and documented forecast dissemination.

A static funding loss is not a humanitarian service reward. Where all counterfactual prediction actions can be scored on training records, sampled feedback offers no data-access advantage; on this data it did not beat the matched full-information controller. This does not resolve whether sequential reinforcement learning would help with authentic, action-dependent relief decisions. An application can display retrospective obligation evidence separately from predictive uncertainty and simulated allocation results without treating any historical dollar number as a measure of unmet need.

The physical and route evidence extensions sharpen two limits of the decision-support framework. The streamflow comparison found no consistent transfer of the initial level-error gains, and the road panel demonstrated that access can depend on vehicle class and reverse after a reopening. These support better evaluation and representation of uncertainty, not operational forecast skill, improved FEMA funding estimates or verified humanitarian effects.

Preserving an archive heading did not resolve discharge availability at the decision cutoff. In a separate synthetic route experiment, extra information helped only under some assumptions about its reliability and cost. These results reinforce the need to measure data availability and quality before making stronger claims about decision support.

The additional checks reinforce two practical limits: authenticate the specific edition and spatial or measurement support before claiming decision-time evidence, and separate expected service from protection against adverse scenarios. The shared scorer makes those comparisons reproducible on fictional inputs, without establishing improved outcomes for relief recipients or a benefit from human–AI advice.

The new results clarify that observed inputs can strengthen a retrospective physical reconstruction without demonstrating an operational forecast, and an activation record can document a decision without establishing service delivery. They do not change the frozen historical benchmark or the FY2025 outcome reservation.

## References

Balcik, B., & Beamon, B. M. (2008). Facility location in humanitarian relief. *International Journal of Logistics Research and Applications, 11*(2), 101–121. https://doi.org/10.1080/13675560701561789

Barber, R. F., Candès, E. J., Ramdas, A., & Tibshirani, R. J. (2023). Conformal prediction beyond exchangeability. *The Annals of Statistics, 51*(2), 816–845. https://doi.org/10.1214/23-AOS2276

Branco, P., Torgo, L., & Ribeiro, R. P. (2017). SMOGN: A pre-processing approach for imbalanced regression. *Proceedings of Machine Learning Research, 74*, 36–50. https://proceedings.mlr.press/v74/branco17a.html

Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research, 16*, 321–357. https://doi.org/10.1613/jair.953

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). https://doi.org/10.1145/2939672.2939785

Coxon, G., Zheng, Y., Barbedo, R., Cooper, H., Fileni, F., Fowler, H. J., Fry, M., Green, A., Gribbin, T., Harfoot, H., Lewis, E., Neto, G. G. R., Qiu, X., Salwey, S., & Wendt, D. E. (2026). CAMELS-GB v2: Hydrometeorological time series and landscape attributes for 671 catchments in Great Britain. *Earth System Science Data, 18*, 4345–4371. https://doi.org/10.5194/essd-18-4345-2026

Federal Emergency Management Agency. (2024). *Mission Assignments* (FEMA Policy 104-010-3). https://www.fema.gov/sites/default/files/documents/fema_policy-104-010-3_mission-assignments_2024.pdf

Geurts, P., Ernst, D., & Wehenkel, L. (2006). Extremely randomized trees. *Machine Learning, 63*, 3–42. https://doi.org/10.1007/s10994-006-6226-1

Holguín-Veras, J., Pérez, N., Jaller, M., Van Wassenhove, L. N., & Aros-Vera, F. (2013). On the appropriate objective function for post-disaster humanitarian logistics models. *Journal of Operations Management, 31*(5), 262–280. https://doi.org/10.1016/j.jom.2013.06.002

Huang, M., Smilowitz, K., & Balcik, B. (2012). Models for relief routing: Equity, efficiency and efficacy. *Transportation Research Part E: Logistics and Transportation Review, 48*(1), 2–18. https://doi.org/10.1016/j.tre.2011.05.004

Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness, J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidjeland, A. K., Ostrovski, G., Petersen, S., Beattie, C., Sadik, A., Antonoglou, I., King, H., Kumaran, D., Wierstra, D., Legg, S., & Hassabis, D. (2015). Human-level control through deep reinforcement learning. *Nature, 518*, 529–533. https://doi.org/10.1038/nature14236

Nguyen, D., Belval, E. J., Wei, Y., Short, K. C., & Calkin, D. E. (2024). Dataset of United States Incident Management Situation Reports from 2007 to 2021. *Scientific Data, 11*, Article 23. https://doi.org/10.1038/s41597-023-02876-8

Peherstorfer, B., Willcox, K., & Gunzburger, M. (2018). Survey of multifidelity methods in uncertainty propagation, inference, and optimization. *SIAM Review, 60*(3), 550–591. https://doi.org/10.1137/16M1082469

Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global surface water and its long-term changes. *Nature, 540*, 418–422. https://doi.org/10.1038/nature20584

Rawls, C. G., & Turnquist, M. A. (2012). Pre-positioning and dynamic delivery planning for short-term response following a natural disaster. *Socio-Economic Planning Sciences, 46*(1), 46–54. https://doi.org/10.1016/j.seps.2011.10.002

Rockafellar, R. T., & Uryasev, S. (2000). Optimization of conditional value-at-risk. *Journal of Risk, 2*(3). https://doi.org/10.21314/JOR.2000.038

Romano, Y., Patterson, E., & Candès, E. J. (2019). Conformalized quantile regression. *Advances in Neural Information Processing Systems, 32*. https://proceedings.neurips.cc/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html

Schnall, A. H., Roth, J., Ellis, B., Seger, K., Davis, M., & Ellis, E. M. (2019). Addressing community needs during the hurricane response and recovery efforts through Community Assessments for Public Health Emergency Response (CASPER): United States Virgin Islands, 2017–2018. *Disaster Medicine and Public Health Preparedness, 13*(1), 53–62. https://doi.org/10.1017/dmp.2019.6

Tellman, B., Sullivan, J. A., Kuhn, C., Kettner, A. J., Doyle, C. S., Brakenridge, G. R., Erickson, T. A., & Slayback, D. A. (2021). Satellite imaging reveals increased proportion of population exposed to floods. *Nature, 596*, 80–86. https://doi.org/10.1038/s41586-021-03695-w

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour, 8*, 2293–2303. https://doi.org/10.1038/s41562-024-02024-1

## Appendix A Reproduction and claim tracing

The evidence checkpoint is b0b6edb229d112dd6d11896a512bf1112414e4f6 on the thesis research continuation branch. Retain the source archives, hashes, package versions and validation populations in the repository. Run the procedures in research/TECHNICAL_GUIDE.md, reading results through research/THESIS_REPRODUCTION.ipynb. The experiment and notebook workflows both passed at this checkpoint. Reproduction of the existing archive does not independently validate the model population. A [separate reviewer notebook](reviewer_notebook/README.md) checks selected published claims from an exact, allowlisted snapshot without retraining; it identifies archived statistics it cannot recompute from the selected inputs.

The first workbook’s API extraction is not fully reproducible from live endpoints because the original retrieval date, filters, joins and expected-resource mapping are not all preserved. A later reconstruction using Declarations v2 and Mission Assignments v1 recreated the analytical structure; it does not regenerate the first workbook byte-for-byte or replace the signed v2 ledger. The frozen replay starts from preserved inputs. See the [lineage crosswalk](DESIGN_AND_DATA_LINEAGE.md).

Evidence map: historical metrics, research/results/track_a/model_metrics.csv; integrated metric registry, research/FINAL_METRICS.csv; matched validation, research/results/forward/; chronological coverage, research/results/uncertainty/; data provenance, research/DATA_SOURCE_REGISTRY.csv and research/SOURCE_AND_FEATURE_MANIFEST.csv; coastal and obligation checks, research/continuous/coastal_transfer/ and research/continuous/weight_influence/; allocation results and figure, research/continuous/transport_pareto/; reserved outcome protocol, research/follow_up/FY2025_LOCK.md.

The inland pilot uses the Iowa Environmental Mesonet HML archive (https://mesonet.agron.iastate.edu/request/hml.php), the USGS Water Data continuous API (https://api.waterdata.usgs.gov/docs/ogcapi/) and monitoring location 04286000. Preserve the raw responses and scripted replay with the source and result manifests. The coastal source screen is documented separately with the USACE Coastal Hazards System study catalogue and the authors’ Bay of Bengal archive (https://doi.org/10.5281/zenodo.15539675). The transport interface derives its data from pinned Batch 14 tables. It does not recalculate or change the underlying simulator.

The optional IMSR staffing supplement has a separate verification path. The [source ledgers and scoring code](https://github.com/leonmarienga/ML-thesis/tree/c48eb035ba31e79234f57a76d53d5765cf23b50c/research/followup_20261128/wildfire_imsr_validation) preserve dates, exact document hashes and the ten-region panel; a separate SQLite comparison reproduces both seasonal metrics. The [restricted pagination follow-up](https://github.com/leonmarienga/ML-thesis/tree/f381ddc33071aa26dbf253be09429fa088c7374a/research/followup_20261128/wildfire_imsr_page_sensitivity) preserves the original panel and scores, releasing only the added verified observations and a separate result. Neither supplement reestimates funding, reads FY2025 outcomes, nor changes artifacts in the fixed supervisor-review package.

**Table T11.** Scope of the [portable reviewer verification handoff](handoff/REPORT.md). The immutable source allowlist assembles an offline review package, not a rerun of the full historical training pipeline.

| Component | What a fresh extraction verified | Excluded claim |
| --- | --- | --- |
| Package | 30 allowlisted members, including 18 pinned evidence files and their evidence manifest; local rebuild matched byte-for-byte. | The package does not contain Word, training data, model weights or reserved outcomes. |
| Notebook | All eight code cells regenerated the nine-claim ledger under isolated Python; the executed notebook records a separate in-process Jupyter run. | Neither complete historical data regeneration nor successful replay of the two documented discrepant scopes. |
| Offline viewer | Structure and interaction checks; the extracted app opened in Chromium and applied the 48-to-15-world closure filter without network requests. | Not an accessibility, participant behavior or operational deployment test. |

Appendix L adds separately archived audit and synthetic scoring artifacts. Its results are not regenerated by the existing executed archive notebook. The evidence and verification routines are linked at the corresponding claims; they are not a representation of clean retraining or independent field validation.

The new evidence in Appendix M has separate versioned scripts and numeric receipts. The existing executed archival notebook does not fit or verify the new rainfall-response model or reproduce the Salima documents. A clean build for the new version must keep these scopes explicit.

## Appendix B Allocation frontier

![Figure B1. Tested transport allocation frontier](figures/B1-archived-transport-frontier.png)

Figure B1. The empirical frontier of tested transport allocation rules. Higher percentages indicate more demand served for each objective. Results use 48 synthetic scenarios drawn from survey-informed demand and assumed transport constraints and are not estimates of real relief effects.


## Appendix C Prospective tabletop evaluation

The [tabletop protocol and synthetic dry-run](tabletop/PROTOCOL.md) specify an unaided condition, a fixed optimizer and assisted review with an initial commitment before advice. The planned comparison keeps participant behavior distinct from scripted simulation and requires written institutional determination before enrollment. No participant evidence is included in this thesis draft.

The common scorer in Appendix L is a standalone candidate for the planned comparison. Use equivalent case constraints and initial information, compare against an unassisted second look, and retain realized arrivals on the evaluation side only. No participant evidence has been collected for this comparison.

The [scripted offline decision trace](https://github.com/leonmarienga/ML-thesis/blob/a3707968e2bd720dc1413bcab12b813608a7ddb9/research/followup_20261128/rq5_decision_trace/README.md) separates the evidence cutoff, initial commitment, automated recommendation, override reason and selected dispatch. It provides no participant evidence or proof of blinding. The [assignment design check](https://github.com/leonmarienga/ML-thesis/blob/1c5bbc5ac9ac198265776f8967c9fffc54f1580a/research/followup_20261128/rq5_assignment_inference/REPORT.md) uses fictional complete records: a paired-session assignment test rejects 0 of 16 equally likely sharp-null assignments at 0.05, whereas treating replicated packet contrasts as independent rejects 4 of 16. This is a counterexample, not a power calculation or field error rate.

## Appendix D Implemented formulations

The symbols below describe distinct analyses, not a single optimization over dollars and service. In E1–E5 the observational unit is a FEMA declaration unless otherwise specified. Dollar quantities refer to recorded Mission Assignment obligations, not economic damage or humanitarian need. E6–E7 distinguish simulated service logistics from an earlier dollar-budget study. Equations are traced to the pinned research implementation rather than used to imply prospective validity.

### E1 Historical funding bands

For the historical workbook's recorded total \(W_i\), the label pipeline uses \(Y_i=\max(0,W_i)\). In USD, let
\[
(b_0,\ldots,b_6) =
(0,100{,}000,1{,}000{,}000,50{,}000{,}000,
200{,}000{,}000,500{,}000{,}000,+\infty).
\]
\[
B(Y_i)=j\quad\text{when}\quad b_j\le Y_i<b_{j+1},
\qquad j=0,\ldots,5.
\]
For finite totals a threshold belongs to the higher class, including exactly 500 million USD. The six-band router passes its **predicted** class to the amount stack; diagnostics using the actual class are oracle diagnostics. This definition does not repair the frozen router's outcome-conditioned rule filters.

Source: [workbook population and right-sided band indexing](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_hazard_features.py#L31-L62).

### E2 Signed obligation through a fixed horizon

For declaration date \(d_i\), an action \(a\) with signed obligation delta \(v_a\) and recorded obligation timestamp \(t_a\), and the set \(\mathcal A_i\) of structurally auditable published actions for declaration \(i\), the separate roll-up is
\[
h_i=d_i+36\ \text{calendar months},\qquad
Y_i^{36}=\sum_{a\in\mathcal A_i}v_a\,\mathbf 1(t_a\le h_i),
\qquad m_i=h_i+90\ \text{days}.
\]
The implementation uses the inclusive **upper** obligation-date cutoff; no lower-date cutoff is imposed. Negative actions are retained, unlike the workbook's clipping in E1. Missing or ambiguous action structure, missing obligation dates or no published rows do not establish valid zero labels. The horizon audit calls a structurally eligible archive row elapsed at snapshot \(s\) when \(m_i\le s\); its at-origin support count requires \(m_i<c_y\), with the strict cutoff in E3. The 90 days delay eligibility, not the sum's action cutoff. The thesis clock starts at the declaration; the three-year reimbursement submission window in FEMA Policy 104-010-3 §8 starts at the end of each assignment's performance period (Federal Emergency Management Agency, 2024). It neither defines this research outcome nor certifies a public reporting vintage. These elapsed checks do not certify first publication, archive completeness or a point-in-time data vintage.

Sources: [signed sums, keys and snapshot status](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_historical_coverage.py#L96-L121); [strict at-origin support](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_obligation_horizon_audit.py#L16-L36) and [snapshot maturity](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_obligation_horizon_audit.py#L73-L84).

### E3 Forward time and episode separation

With fiscal year \(f_i\), incident start \(s_i\), declaration date \(d_i\), and incident end \(e_i^*\) (start substituted if end is missing), let \(g_i\) be the connected event group. In the purged forward pipeline,
\[
H_y=\{i:f_i=y\},\qquad
c_y=\min_{i\in H_y}\min(s_i,d_i),
\]
\[
T_y=\{i:f_i<y,\ e_i^*<c_y,\ g_i\notin\{g_j:j\in H_y\}\}.
\]
Inner validation uses the two preceding eligible fiscal-year origins \(y-2,y-1\), applying the same split to the already purged \(T_y\). Available hazard-source IDs and overlapping same-state, same-hazard incidents connect cases into groups; this cannot rule out unobserved links. The historical leave-fiscal-year-out reconstruction is different and can train on later fiscal years. The fixed-split CQR experiment in E5 also has its own fiscal-year-only fit/calibration/test design and should not be described as episode-purged. A separate forward sensitivity applied \(d_i+36\) calendar months \(<c_y\) to workbook outcomes as a **label-age proxy**, not as certified availability and not as the signed-plus-90-day endpoint in E2.

Sources: [forward split](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_forward_models.py#L43-L58), [inner splits](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_forward_models.py#L149-L169), [source-connected groups](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_hazard_features.py#L239-L264) and [label-age proxy](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_decision_time_followup.py#L73-L89).

### E4 Log-dollar fitting, scoring and paired uncertainty

For the ordinary forward regressor, the target transformation and back-transform are
\[
z_i=\log(1+Y_i),\qquad
\widehat Y_i=\min\{\max_{j\in T_y}Y_j,\ \max(0,\exp(\widehat z_i)-1)\}.
\]
Model selection for amounts scores dollar mean absolute error. Log-dollar is a fitting **scale**, not a universal training loss: Ridge uses squared residuals with an \(L_2\) penalty, histogram boosting is configured for absolute error, and the tree regressors use their unchanged defaults. On a scored set of \(n\) matched declarations,
\[
\operatorname{MAE}=\frac1n\sum_i|Y_i-\widehat Y_i|,\qquad
\operatorname{logMAE}=\frac1n\sum_i|\log(1+Y_i)-\log(1+\widehat Y_i)|.
\]
For a paired comparison let \(a_i=|Y_i-\widehat Y_{i,A}|-|Y_i-\widehat Y_{i,B}|\); for routing substitute the difference of two correctness indicators. For each of 3,000 draws, resample the observed \(G\) event-group IDs with replacement. If \(m_g\) is the multiplicity of group \(g\) in a draw, the resampled difference is
\[
\Delta^* =
\frac{\sum_g m_g\sum_{i:g_i=g} a_i}
     {\sum_g m_g n_g},\qquad n_g=\#\{i:g_i=g\}.
\]
The interval is the 2.5th and 97.5th percentiles. This pairs models on declarations and weights by declarations within the resampled groups, rather than averaging group means with equal weight. The primary forward-code comparator here is the fixed retrospective-metadata ablation. This is not the distinct target-blind replacement trial's macro-F1 bootstrap.

Sources: [estimators, target and scores](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_forward_models.py#L61-L103), [inner selection](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_forward_models.py#L169-L190) and [paired bootstrap](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_forward_models.py#L237-L253).

### E5 Interval construction and empirical coverage

For nominal level \(\gamma\) and \(n_c\) calibration scores sorted \(r_{(1)}\le\cdots\le r_{(n_c)}\), both archived pipelines use
\[
k=\lceil(n_c+1)\gamma\rceil,\qquad
q_\gamma=
\begin{cases}
r_{(k)}, & k\le n_c,\\
+\infty, & k>n_c.
\end{cases}
\]
The forward residual procedure calibrates on earlier forward predictions, excludes groups present in the held year, and skips calibration sets with fewer than 30 rows. With \(g(u)=u\) or \(\log(1+u)\), it uses \(r_i=|g(Y_i)-g(\widehat Y_i)|\) and
\[
[L_i,U_i] =
\left[g^{-1}\!\left(\max(0,g(\widehat Y_i)-q_\gamma)\right),
       g^{-1}\!\left(g(\widehat Y_i)+q_\gamma\right)\right].
\]
The separate fixed-split CQR trial fits log-dollar quantile models through FY2018, calibrates in FY2019, and tests on FY2020–24. At each row, sort the two model outputs \(\ell_i\le u_i\) from nominal quantiles \((1-\gamma)/2\) and \((1+\gamma)/2\). Its score is
\[
r_i=\max(\ell_i-z_i,\ z_i-u_i).
\]
The score is not truncated at zero. On test cases it returns \(\exp(\operatorname{clip}(\ell_i-q_\gamma,0,700))-1\) and \(\exp(\operatorname{clip}(u_i+q_\gamma,0,700))-1\); the code does not sort the endpoints again after applying \(q_\gamma\). Where scored, interval width and empirical coverage are
\[
w_i=U_i-L_i,\qquad
\widehat C=\frac1n\sum_i\mathbf 1(L_i\le Y_i\le U_i).
\]
Comparing nominal and empirical coverage is not a guarantee under chronological drift or within a sparse funding band. Table T8 compares an archived dollar-residual interval and a distinct CQR pipeline on matched cases; it does not isolate the effect of the interval algorithm alone.

Sources: [forward residual calibration and metrics](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_uncertainty.py#L14-L65); [CQR rank, splits, scores and intervals](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/cqr_track_b_fixed_split.py#L15-L77).

### E6 Simulated service, stock and equity

In the two-wave service experiment **without transport constraints**, consider one service. With opening stock \(I_0\), branch replenishment \(I_j\), and requests \(D_{t,z}\), the stage-1 decision \(x_z\) is shared across planning branches; the planned stage-2 delivery \(y_{j,z}\) may vary:
\[
0\le x_z\le D_{0,z},\quad 0\le y_{j,z}\le D_{j,z},\qquad
\sum_z x_z\le I_0,\quad \sum_z(x_z+y_{j,z})\le I_0+I_j.
\]
A configured proportional floor multiplies the equal-fraction reference \(P_z(D,I)=D_z\min(1,I/\max(1,\sum_zD_z))\) using stage stock and the branch replenishment separately, not the combined stock. The risk-neutral first-stage LP maximizes vulnerability-weighted stage-1 delivery plus 0.92 times the equally averaged planning-branch stage-2 delivery. For the risk-sensitive form, let \(w_z=1+2v_z\) and \(\mathcal U_j=\sum_z w_z(D_{0,z}+D_{j,z}-x_z-y_{j,z})\). The code subtracts the penalty \(0.60(\eta+\sum_{j=1}^8 \xi_j/(0.25\cdot8))\) from the delivery objective, with \(\xi_j\ge\mathcal U_j-\eta\) and \(\eta,\xi_j\ge0\). It evaluates eight equally weighted planning branches. The simulated second wave instead uses its realized replenishment plus nonnegative stock carryover, then dispatches without seeing or using the previously planned branch allocation.

For both this service study and the transport evaluation in E7, let \(S_z\) and \(D_z\) sum delivered units and requests over services and both realized waves for zone \(z\). With the assigned high-vulnerability set \(\mathcal V=\{z:v_z\ge0.69\}\),
\[
C_{\mathrm{total}}=\frac{\sum_zS_z}{\sum_zD_z},\qquad
C_{\mathrm{high}}=\frac{\sum_{z\in\mathcal V}S_z}{\sum_{z\in\mathcal V}D_z},\qquad
C_{\mathrm{min}}=\min_{z:D_z>0}\frac{S_z}{D_z}.
\]
Total unserved units in the transport study are \(\sum_z(D_z-S_z)\). A closed route with positive demand remains in the denominator. These quantities weight requests rather than counties or historical dollars, and the least-served zone need not be high-vulnerability. In the older, single-unit allocation simulation (not the transport result), wave capacity adds to carried unspent budget, capped dispatch serves arrived cases, final credited service is \(\min(D_i,\sum_t x_{i,t})\), and final vulnerability-weighted coverage weights numerator and denominator by \(1+v_i\). That earlier simulation's weighted wait sums \((1+v_i)\max(0,D_i-\sum_{\tau\le t}x_{i,\tau})\) over arrived cases after each wave.

Sources: [service vulnerability and branches](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_service_scenarios.py#L14-L21), [stock LP, proportional floor and recourse](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_service_scenarios.py#L59-L101), [realized dispatch and service metrics](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_service_scenarios.py#L127-L157) and [older single-unit simulation](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_allocation.py#L86-L125).

### E7 Transport constraints and the separate legacy RL budget

**Transport formulation.** For a stage, shipment \(x_{s,z}\) of service \(s\) to zone \(z\) yields delivered service \(a_{s,z}x_{s,z}\), where \(a\) is the simulated on-time arrival yield. Let \(D_{s,z}\) be requests, \(I_s\) available stock, \(R_z\) route cargo capacity, \(K\) total handling/storage capacity, and \(c_s,v_s\) normalized cargo and volume coefficients. The stage LP uses
\[
\begin{aligned}
\rho P_{s,z}&\le x_{s,z}\le D_{s,z}/a_{s,z},\\
\sum_z x_{s,z}&\le I_s,\\
\sum_s c_s x_{s,z}&\le R_z,\\
\sum_{s,z}v_s x_{s,z}&\le K.
\end{aligned}
\]
Here \(P\) is the feasible equal-fraction **shipment** reference. It starts from \(D_{s,z}/a_{s,z}\) on positive-route, positive-stock entries and zero otherwise, and scales all entries by a common factor: the minimum of 1, each feasible route capacity/load ratio, each feasible service stock/load ratio, and \(K/\max(1,\text{total volume load})\). Zero route or stock load generates no limiting ratio. Thus \(\rho\in\{0,0.1,\ldots,1\}\) reserves a fraction of feasible reference shipments, not a universal minimum service fraction. The static LP maximizes weighted delivered units; weights are 1, \(1+2v_z^{\mathrm{vuln}}\), \(1/\max(1,\sum_s D_{s,z})\), or \(1+v_z^{\mathrm{vuln}}\) for efficiency, vulnerability, geography or mixed. Max-min first maximizes common coverage of eligible demand and then maximizes total delivery while preserving that coverage up to numerical tolerance. The optimization's eligible demand excludes zero-stock services and closed routes; evaluation still counts their unmet demand. The code does not model road-link travel times, route paths, vehicle routing, depot siting or fleet schedules. Delays are represented by reduced arrival yield and capacities.

For four planning branches, stage-1 flow \(x^{(0)}\) is shared; stage-2 stock constraints are \(\sum_z (x^{(0)}_{s,z}+x^{(j)}_{s,z}) \le I_s^{(0)}+I_s^{(j)}\). Route and handling limits remain per stage and branch. With \(A_t=\sum_{s,z}(1+2v_z^{\mathrm{vuln}})a_{s,z}^{(t)}x_{s,z}^{(t)}\) and \(\mathcal L_j=\sum_{s,z}(1+2v_z^{\mathrm{vuln}})(D_{s,z}^{(0)}+D_{s,z}^{(j)})-A_0-A_j\), the expected objective maximizes \(A_0+0.95\overline A\) over the four branches. The worst-branch objective minimizes \(\max_j\mathcal L_j-0.05(A_0+0.95\overline A)\). The CVaR variant minimizes
\[
-(A_0+0.95\overline A)+0.60\left(\eta+\frac1{0.25\cdot4}\sum_{j=1}^4 \xi_j\right),
\quad \xi_j\ge\mathcal L_j-\eta,\quad \eta,\xi_j\ge0.
\]
Only the first-stage allocation is retained. The actual second stage adds unused stock to realized incoming supply and, for those recourse options, re-solves the vulnerability-priority LP. Pareto comparisons maximize E6 service metrics across evaluated settings, not across all possible networks.

Sources: [transport constants, proportional shipments and static LP](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_transport_pareto.py#L16-L114), [planning and hard feasibility](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_transport_pareto.py#L117-L169) and [realized service and frontier](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_transport_pareto.py#L196-L230).

**Legacy dollar-budget task.** Let \(M_t\) be the base recommendation, \(L=\max(\text{released},1)\) and \(R=\max(\text{remaining},0)\) at the time the observation is generated. The notebook state is
\[
\left(\frac{\log(1+M_t)}{25},\frac R L,
      \frac{L}{8{\times}10^9},\frac{L-R}{L},
      \min\!\left(10,\frac{M_t}{\max(R,1)}\right),
      \min\!\left(10,\frac{M_t}{L}\right)\right).
\]
The code sanitizes nonfinite state entries. At the beginning of a step a due page release is applied once, capped by total budget minus prior releases (page 1 is funded at reset). Thus at a release boundary the state used to select the action may precede the release update, while the spending cap and reward use the post-release balance. Given multiplier \(m_t\in\{0.40,0.55,0.70,0.85,1.00,1.10\}\), the amount actually allocated and remaining balance are
\[
X_t=\min\{\max(M_t m_t,0),\max(R_t^+,0)\},\qquad
R_t'=R_t^+-X_t,
\]
where \(R_t^+\) is balance after the due release. For \(Y_t^+=\max(0,\text{recorded funding})\), \(L_t^+=\max(1,\text{released after update})\), the implemented reward is
\[
\begin{aligned}
r_t={}&-|\log(1+X_t)-\log(1+Y_t^+)|\\
 &-\mathbf 1(R_t'<0)(10+20|R_t'|/L_t^+)\\
 &-1.5\,\mathbf 1(Y_t^+>0,\ X_t<0.25Y_t^+)\\
 &-0.5\,\mathbf 1(1-R_t'/L_t^+>0.95)\\
 &-0.25\,\mathbf 1(\text{terminal},\ R_t'>0)\,R_t'/L_t^+ .
\end{aligned}
\]
The hard cap makes the negative-balance penalty inactive in valid steps, so no overspend is not evidence of a learned DQN property. This reward measures performance against a historical dollar reference, not measured unmet service. Resampled episodes do not provide independent-disaster validation.

Source: [legacy notebook](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/reinforcement_learning.ipynb), zero-based cells 6 (constants), 9 (reward), 11 (state and transition) and 33 (tuned evaluation wrapper).

## Appendix E Retrospective physical records and decision-time provenance

### E.1 Archived Canadian wildfire growth

The Canadian Fire Spread Dataset (CFSDS) derives spatially interpolated progression from satellite detections and final perimeters. The archived v1.1 daily summaries were used for two retrospective comparisons, not treated as measurements available at the time of an incident. The [constant-speed trial](https://github.com/leonmarienga/ML-thesis/tree/638f8419f8ca655d082a2699b696ca929f9ac18c/research/followup_20261128/cfsds_radial_growth) projected a fixed next-day increment in equivalent-circle radius, using two lagged cumulative areas and no fitting. The [damping comparison](https://github.com/leonmarienga/ML-thesis/tree/ae8f78d4b795a5d2ad4647ddad454c2e20bc3505/cfsds_damping) trained on 2013–2017; 2018–2019 were descriptive, and the 2020–2022 archive seasons were held separately. It compared age-binned real-data shrinkage of yesterday's growth, a real-data radial damping model and a radial model that replaced one quarter of its fitting objective with error on simulated damping draws. That simulation used training states only. Both trials required same-fire consecutive calendar dates and adjacent growth to agree with cumulative-area changes to 0.01 ha. These design choices do not authenticate a decision-time feature.

**Table T13.** Mean absolute error (MAE, hectares) averaged first within fire and then equally across qualifying fires. The challenger is fixed constant radial speed in 2023–2024 and the synthetic-prior radial model in 2020–2022. The two trials have different seasons and no pooled performance claim.

| Study and year | Fires | Days | Persistence | Real area shrinkage | Real radial | Tested challenger |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Constant speed: 2023 | 582 | 14,098 | 596.86 | n/a | n/a | 714.76 |
| Constant speed: 2024 | 340 | 7,637 | 528.08 | n/a | n/a | 728.98 |
| Synthetic prior: 2020 | 24 | 149 | 1082.80 | 999.23 | 961.58 | 960.91 |
| Synthetic prior: 2021 | 371 | 6,194 | 425.05 | 362.48 | 373.27 | 395.55 |
| Synthetic prior: 2022 | 241 | 4,207 | 351.94 | 314.42 | 317.71 | 334.05 |

The constant-speed challenger was worse than persistence in both seasons. The synthetic-prior challenger reduced error versus unshrunk persistence in all three years but failed its predeclared comparisons against the closer real-data alternatives. The conditional paired 95% fire-bootstrap intervals for synthetic minus real-only radial MAE were 2020: [-96.15, +97.96]; 2021: [6.88, +37.90]; 2022: [2.69, +30.77]. Neither analysis validates a prospective forecast.

A post-result [transition audit](https://github.com/leonmarienga/ML-thesis/blob/ae8f78d4b795a5d2ad4647ddad454c2e20bc3505/cfsds_damping/restart-audit.json) found 47, 904, 519 mapped zero-to-positive transitions in 2020–2022, respectively. Every transition failed the target-side reconciliation rule, including some that also failed on the preceding day. In the separately checked development seasons, all zero rows immediately preceding a mapped restart carried its later cumulative total: 429/429 transition sequences in 2018 and 187/187 in 2019 among sequences with an earlier positive observation. The [field audit](https://github.com/leonmarienga/ML-thesis/tree/655e5de024a4c3bc78ca14b4692428005db4ef07/cfsds_damping) therefore excludes that derived cumulative field as a verified earlier input. This does not establish the updated archive's exact preprocessing instructions. An alternative data source would need to establish at-date observation values, handle explicit zeros and gaps separately, and evaluate restarts on a fresh cohort.

### E.2 Archived tropical-cyclone forecast/advisories

The [39-cutoff feasibility audit](https://github.com/leonmarienga/ML-thesis/tree/5205fa05169de0e42489e34ba8c401aa87b474f4/nhc_as_issued) locked 13 storms and retrospective landfall origins, then examined +24, +48 and +72 hour cutoffs. The latest NOAA forecast/advisory indexed within the preceding 12 hours was nominated. The audit compared the same storm, advisory number and full bulletin body across the NOAA Web and Iowa Environmental Mesonet (IEM) archives. It distinguished model initialization, declared issue and WMO header times instead of treating them as interchangeable. A declared issue or WMO time is still not a timestamp of when an independent person received the exact version.

**Table T14.** Status of the 39 fixed cutoffs. Each row has 13 cases. Header times outside the tolerance were 16–27 minutes earlier than the nominal issue; they are not demonstrated late public deliveries.

| Cutoff | Supported clocks | No recent edition | Outside clock tolerance | Inventory incomplete | KNHC identity unmatched |
| --- | ---: | ---: | ---: | ---: | ---: |
| +24 hours | 6 | 0 | 6 | 0 | 1 |
| +48 hours | 3 | 8 | 1 | 1 | 0 |
| +72 hours | 2 | 8 | 2 | 1 | 0 |

An out-of-cohort Dorian correction shared nominal 15:00 UTC with its earlier edition but had distinct WMO header clocks (14:53 and 15:03) and a changed body. A [separate four-storm extraction check](https://github.com/leonmarienga/ML-thesis/tree/a3bc617991f5c2d732b417ff8ef76d786747d4cc/nhc_handoff_fixtures) passed 6/8 forecast/advisory fixtures. The Florence correction independently showed mismatched version counts under a nominal IEM key, even with both headers before nominal. The other exception, Ophelia .012, had an official Weather Prediction Center (WPC) forecast/advisory but no matching raw IEM bulletin in the queried window. An earlier targeted Helene check verified an exact WPC body against an archived IEM bulletin but did not recode the 39-cutoff cohort. These are acquisition and version-control results. No funding label, humanitarian delivery outcome or protected fiscal year was used.

### E.3 Source notes
- Barber, Q. E., Jain, P., Whitman, E., Thompson, D. K., Guindon, L., Parks, S. A., Wang, X., Hethcoat, M. G., & Parisien, M.-A. (2024). The Canadian Fire Spread Dataset. *Scientific Data, 11*, Article 764. https://doi.org/10.1038/s41597-024-03436-4. Publisher data and update archive: https://doi.org/10.17605/OSF.IO/F48RY.
- National Hurricane Center. *2017 Hurricane Season forecast verification report*. https://www.nhc.noaa.gov/verification/pdfs/Verification_2017.pdf. Official archive and product overview: https://www.nhc.noaa.gov/data/.
- National Weather Service. (2023). *Service Change Notice 23-18: Operational WPC tropical cyclone text products*. https://www.weather.gov/media/notification/pdf_2023_24/scn23-18_wpc_tropical_text_products_t2o.pdf.
- Iowa Environmental Mesonet. (2020). *NWS Text back to 1983*. https://mesonet.agron.iastate.edu/onsite/news.phtml?id=1408.


## Appendix F Incomplete requests and simulated minimum service

### F.1 Matched request-undercount stress test

The [matched test](https://github.com/leonmarienga/ML-thesis/tree/5bfb52550c8264cc1e1fc4229f1d0c5813070e0a/request_undercount) held the 48 two-stage synthetic worlds and the ten tested policy/floor settings fixed. Uniform and access-concentrated loss removed the same volume at each stage and in planning branches. The latter assigns more missing requests to lower-capacity routes. The optimizer used masked requests; only the evaluator knew underlying need. Initial stock, transport and loss constraints did not change. The no-undercount control matched all 480 frozen world-policy scores on six outputs. No zone with positive need was closed for every relevant stage.

**Table T15.** Unchanged max-min objective without an added floor constraint, 48 matched synthetic worlds; entries average the world-level ratios.

| Reporting assumption | Underlying overall | Underlying high-vulnerability | Underlying least-served | Reported least-served |
| --- | ---: | ---: | ---: | ---: |
| Full reporting | 48.14% | 48.41% | 40.30% | 40.30% |
| 25% uniform loss | 45.25% | 45.61% | 38.21% | 50.95% |
| 25% access-concentrated loss | 45.48% | 41.70% | 25.39% | 51.30% |

At 25% loss, access-concentrated relative to uniform loss reduced the underlying least-served share by 12.82 percentage points (descriptive paired scenario-bootstrap 95% interval -15.35 to -10.33), even though the reported least-served share rose 0.35 points. The latter uses only the visible requests. At loss levels of 10%, 25% and 40%, respectively, 37, 108, 253 of 2,160 within-world policy pairs reversed their ordering between denominators. The pairs share worlds and are not independent trials. This tests a simulated missingness pattern, not a real reporting mechanism or a new cohort of disasters.

### F.2 When an explicit ceiling supplies a sharp bound

The [separate single-stage fixture](https://github.com/leonmarienga/ML-thesis/tree/5808624be458cc2d85c4754a516fce30312bb1d7/research/followup_20261128/completeness_bounds) made no use of the preceding worlds. Suppose positive reports R_i undercount true need D_i and an external ceiling U_i is credible for every zone. For feasible dispatch x and the modeled potential service fraction min(1, x_i / D_i), evaluation at U gives the sharp lower floor and evaluation at R the sharp upper floor over the product set R_i ≤ D_i ≤ U_i. Each ratio decreases as need increases, and both corners are allowed. If any zone can have arbitrarily large need, a finite dispatch gives a floor with infimum zero. This statement assumes no unmodeled delivery loss and is not a lower bound on actual relief delivered.

**Table T16.** Mean modeled least-served shares in 300 independently generated three-zone synthetic worlds. Both policies see the same dispatch constraints; the ceiling-aware policy maximizes the worst covered fraction under the declared ceilings. The two fixed dispatches per world are evaluated in all three regimes. Counts are per world, not people.

| Hidden need regime | Report-only policy | Ceiling-aware policy | Difference (pp) | Better / tied / worse | Lower endpoint failures, A / B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Valid, random interior | 31.08% | 33.48% | +2.41 | 119 / 132 / 49 | 0 / 0 |
| Valid, all ceilings reached | 22.77% | 28.45% | +5.68 | 198 / 102 / 0 | 0 / 0 |
| Extra need, bound may be exceeded | 26.01% | 30.39% | +4.38 | 161 / 116 / 23 | 89 / 79 |

The worst-case result is partly by construction and is not independent support for field use. The ceiling-aware policy attempted 15 certifications of a 50% service floor and two were false in the extra-hidden-need arm. The added need exceeded a ceiling in 103 of 300 worlds; not all such worlds had an incorrect lower floor because another zone could still set the minimum. A real system without independently supported ceilings and actual delivery verification should not certify a positive service floor. The [offline companion](https://github.com/leonmarienga/ML-thesis/tree/82289b54414564adc0fafc9d194db7c5b3360494/research/followup_20261128/undercount_viewer) shows both denominators without estimating missing requests from user data. Browser-based interaction and exposure in Chromium's accessibility tree do not establish spoken screen-reader behavior, user-study results or field effectiveness.


## Appendix G Conditional service loss after dispatch

### G.1 Purpose and design

This follow-up asks whether a fair allocation on paper remains fair when shipments to higher-vulnerability zones are less likely to arrive within the service horizon. It differs from Appendix F, where the dispatcher sees incomplete requests. Here all demand denominators, forecasts, stocks, route capacities and precommitted decisions stay fixed. The [archived implementation and replay](https://github.com/leonmarienga/ML-thesis/blob/8b2028f3e5f1d68b4920405430fe4bfe89349edd/research/followup_20261128/rq4_arrival_yield/REPORT.md) reconstruct two dispatch stages for three zero-floor policies in the same 48 synthetic worlds, with parity against 144 archived world-policy summaries. The evaluation multiplies the baseline arrival fractions for all five commodities in the three highest-vulnerability zones by 0.90 or 0.75. It does not reroute or reoptimize. Delayed units are unserved within the modeled horizon, not necessarily permanently lost.

### G.2 Results

**Table T17.** Mean least-served-zone coverage across 48 matched synthetic worlds. The 95% intervals summarize the paired, within-stratum world bootstrap, not uncertainty about real deliveries. Shock levels are relative changes in arrival yield; the final column reports percentage points.

| 0% floor policy | Baseline least-zone | 10% yield loss | 25% yield loss | 25% change (pp), with descriptive interval |
| --- | ---: | ---: | ---: | ---: |
| Efficiency | 22.89% | 21.51% | 19.03% | -3.85 [-5.58, -2.42] |
| Vulnerability priority | 8.15% | 8.13% | 7.62% | -0.54 [-1.34, 0.00] |
| Max-min | 40.30% | 36.57% | 30.80% | -9.50 [-11.20, -7.88] |

At the 25% loss setting the identity of the least-served zone set changed in 23/48 max-min worlds. The absolute decrease was 15.71 points in normal worlds, 9.84 in delay worlds, and 2.88 in closure worlds. On average the three policies retained their order for total, high-vulnerability and least-zone coverage, both pooled and within each transport regime. A separate exploratory within-world comparison found strict pairwise reversals in 15/48 worlds for total coverage and 6/48 worlds for least-zone coverage, despite the unchanged rankings of means. This is not additional independent replication.

### G.3 Interpretation and limits

Uniform proportional loss in the selected zones necessarily scales that subgroup's aggregate coverage by the same factor. The new diagnostic is how the minimum and its location change across otherwise fixed plans. A small fall in closure worlds does not demonstrate resilience, because already-low or zero service leaves little to lose. Without time-stamped arrival data, neither the magnitude of the shock nor its concentration is established for a real relief system. The experiment estimates no adaptive benefit, need outside the simulator, or real effectiveness. This result does not change the historical funding benchmark or support a human-participant claim.


## Appendix H Archived cyclone rainfall on common land support

### H.1 Design and eligibility

The [locked study](https://github.com/leonmarienga/ML-thesis/blob/175e84637895e9c189915037ac20a120feffa0ad/research/followup_20261128/hrrr_areal_cohort/PROTOCOL.md) compared archived High-Resolution Rapid Refresh (HRRR) second-day rainfall with National Weather Service Stage IV in eight named Atlantic storm families from 2021 to 2024. It excluded the Helene discovery case. Each family used the UTC 12-to-12 day containing the summary time of its selected National Hurricane Center landfall bulletin. The HRRR 12 UTC run initialized 24 hours before the target day. The candidate subtracts the same-run cumulative 24-hour field from the cumulative 48-hour field. The comparator repeats the 24-hour **forecast** amount into the target day. It uses no later observed rainfall.

All three fields were compared at common valid 2 km land-mesh centers within a 50 km disk around the nominal bulletin position. The shoreline mask, centers and weather-source metadata were frozen before evaluating rainfall. This is a retrospective selection of location and period, not a claim that the evaluation area was known when the model run began. Stage IV is a retrospective multisensor analysis, not error-free ground truth. The case series uses no FY2025 outcomes.

### H.2 Results

**Table T18.** Mean rainfall on the common land support, by storm family. Delta is candidate absolute error minus comparator absolute error of the storm's areal mean. All rainfall and error quantities are in millimetres. Negative delta favors the candidate.

| Storm | Centers | HRRR 24–48 h | Forecast persistence | Stage IV | Delta |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elsa 2021 | 1,199 | 44.48 | 9.77 | 54.89 | −34.70 |
| Ida 2021 | 489 | 205.32 | 8.32 | 153.72 | −93.80 |
| Ian 2022 | 820 | 29.82 | 119.35 | 161.31 | +89.53 |
| Nicole 2022 | 1,063 | 59.70 | 4.58 | 65.35 | −55.11 |
| Idalia 2023 | 1,010 | 70.95 | 4.74 | 55.00 | −34.32 |
| Ophelia 2023 | 1,039 | 90.90 | 5.64 | 116.02 | −85.26 |
| Debby 2024 | 993 | 115.13 | 7.62 | 164.78 | −107.51 |
| Francine 2024 | 731 | 92.20 | 84.57 | 115.44 | −7.64 |

All eight cases passed the matching and land-support gates. They were weighted equally: mean absolute error was 39.14 mm for HRRR and 80.24 mm for persistence, with a paired mean difference of −41.10 mm and median difference of −44.91 mm. The candidate was closer in 7 of eight storms. Ian was worse by 89.53 mm; its signed HRRR error was −131.49 mm. The leave-one-storm-out means ranged from −59.76 to −31.62 mm. This range describes how individual storms influence the series, not inferential uncertainty on a broader population. A separate nearest-neighbor warp matched the native-cell calculations on 7,344 common centers and all 24 areal means. The check validates implementation, not independent storms. See the [full result and replay](https://github.com/leonmarienga/ML-thesis/blob/175e84637895e9c189915037ac20a120feffa0ad/research/followup_20261128/hrrr_areal_cohort/RESULTS.md).

### H.3 Limits of transfer

The simple persistence comparator often had little forecast rainfall in the preceding window; the comparison is not evidence against a stronger dynamical benchmark. The purposive cohort does not represent all tropical cyclones or all locations, and areal averaging can hide displacement and local extremes. The archive checks do not establish exact first-public release or receipt of the two HRRR fields. A defensible operational evaluation would require a prospective spatial rule, a verifiable availability clock, a stronger comparator and a separately locked storm cohort. No flood-flow, damage, obligation, need or allocation endpoint was evaluated.


## Appendix I Funding research evidence map

**Claim trace:** [anchor](../../../funding_rl/README.md), [timing and inputs](../../../funding_rl/OOF_LEDGER.md), [static pilot](../../../funding_rl/STATIC_RESULTS.md), [band sensitivity](../../../funding_rl/BAND_COUNT_RESULTS.md), [matched screen](../../../funding_rl/MATCHED_SCREEN_RESULTS.md), [reward sensitivity](../../../funding_rl/REWARD_ACTION_RESULTS.md), [physical enrichment](../../../funding_rl/PHYSICAL_CONTROLLER_RESULTS.md).

Use the result-specific numerical environment, the immutable pre-FY2025 inputs and the explicitly earlier/episode-purged memberships. The funding reports record both working and failed parity gates. Prefer the complete historical prediction ledgers and standalone checks to the summary table when reproducing any value. No sequential financial controller or independent prospective validation is claimed.

## Appendix J Hydrology and road evidence chain

- [Louisiana replay, units and hydrographs](https://github.com/leonmarienga/ML-thesis/blob/60c36485c4fe5db52be37214fbc2415f1e71a201/research/streamflow_vintage/NWM_PILOT_RESULTS.md); [four-episode protocol, input receipts and comparison](https://github.com/leonmarienga/ML-thesis/blob/98534d405f8a1bf42f7c76a8ad6b57bc52e67d1e/research/streamflow_vintage/multi_cohort/MULTI_EVENT_RESULTS.md); [short-range native archive metadata](https://github.com/leonmarienga/ML-thesis/blob/ea88a51d32274fd66f227cf41f5123e8bbe57b9f/research/streamflow_vintage/operational_metadata/OPERATIONAL_ARCHIVE_AUDIT.md).
- NOAA, [National Water Model retrospective archive](https://registry.opendata.aws/nwm-archive/); USGS, [Water Data continuous observations](https://api.waterdata.usgs.gov/docs/ogcapi/migration/) and [July 29, 2022 Kentucky gauge alert](https://water.usgs.gov/alerts/item_2022-07-29_09%3A35%3A12.html).
- NCDOT notice sequence: [November 5, 2024 estimate](https://www.ncdot.gov/news/press-releases/Pages/2024/2024-11-05-i-40-gorge-two-lanes.aspx), [December 20 delay](https://www.ncdot.gov/news/press-releases/Pages/2024/2024-12-20-i-40-gorge-delay.aspx), [February 11, 2025 plan](https://www.ncdot.gov/news/press-releases/Pages/2025/2025-02-11-i-40-gorge-open.aspx), [February 26 restriction notice](https://www.ncdot.gov/news/press-releases/Pages/2025/2025-02-26-i-40-reopens-unusual-conditions.aspx), and [June 3 confirmation](https://www.ncdot.gov/news/press-releases/Pages/2025/2025-06-03-ncdot-selects-sites-rebuild-I-40-helene.aspx). TDOT, [June 19 directions affected](https://www.tn.gov/tdot/news/2025/6/19/weekly-east-tennessee-construction-report-for-june-19-25--2025.html).
- [Offline vehicle eligibility builder, browser QA and scope](https://github.com/leonmarienga/ML-thesis/blob/096523682dab03922ce23949278ed3280d140b1e/research/prototype_i40/REPORT.md). All eligibility is limited to the modeled road segment and stated vehicle classes. No study participants or real dispatch actions were involved. No FY2025 reserved FEMA outcomes were accessed.

## Appendix K Archived Saint Helena forecasts and clean replay scope

- [CNRFC acquisition report and clock audit](https://github.com/leonmarienga/ML-thesis/blob/670fcf69f1b4874b4ef9e7f87c296578dc5ae296/research/streamflow_vintage/cnrfc_napa_cohort/REPORT.md); [locked scoring protocol](https://github.com/leonmarienga/ML-thesis/blob/cb6a7c94a7ecfd94008ddb7684e20694b8c013d9/research/streamflow_vintage/cnrfc_napa_cohort/SCORE_PROTOCOL.md); [scored report, exact sample ledger and independent recomputation](https://github.com/leonmarienga/ML-thesis/blob/0b554b6d84f66f96eed4c82efb5727e1aea03094/research/streamflow_vintage/cnrfc_napa_cohort/SCORE_RESULTS.md).
- [USGS Saint Helena station 11456000](https://waterdata.usgs.gov/ca/nwis/uv/?site_no=11456000); [CNRFC HEFS technical guide, §8](https://www.cnrfc.noaa.gov/documentation/hefsAtCnrfc.pdf), retrieved revision dated 13 October 2026, document SHA-256 `f74559e616e1342ed3e3d9a17bdd4930dbeef424293e796b2e3f1cc6a7901824`. The later guide describes products, not historic dissemination receipts.
- [Batch 5 targeted CPU-dispatch replay](https://github.com/leonmarienga/ML-thesis/blob/6a57bebc49e2d3f50860ef14bb5b109136cecde8/research/reproducibility/batch5_numpy_dispatch/REPORT.md) recovered exact decompressed output for four affected ablation tables under the originally declared CPU mask. [Batch 11 targeted CPU-dispatch replay](https://github.com/leonmarienga/ML-thesis/blob/73a4f395fb63b88d98e56435e55e9402c3867c28/research/reproducibility/batch11_numpy_dispatch/REPORT.md) recovered the exact inner-selection table with the same mask and did not relax numeric tolerances. This does not close the [separate archived FY2022 router probability gate](https://github.com/leonmarienga/ML-thesis/blob/786ef3d49f1e61149a9a24be6017ed6eb0b414ed/research/funding_rl/router_dispatch/REPORT.md).
- [Clean reader-side rehearsal of the delivered ZIP](https://github.com/leonmarienga/ML-thesis/blob/549f8eb99f02dc95c332471a983026fca9040f1e/research/manuscript_hydrology/reader_release/REPORT.md): clean offline viewer, exact archive identity, six isolated Python code cells against 56 pinned evidence files plus the catalog and verifier. This is a replay of archived calculations, not end-to-end model fitting or a Jupyter server test.

No result in this revision authorizes operational flood alerts, a funding model promotion or a claim about humanitarian needs, logistics effectiveness or human participants. Frozen Track A and all 143 FY2025 outcomes remained untouched.

- [NOAA HADS observation-clock audit and bounded extracts](https://github.com/leonmarienga/ML-thesis/blob/dee64440aa9bb4e3b4b6b2fa32bce43b32486294/research/streamflow_vintage/hads_clock/REPORT.md); [NOAA archive metadata](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01673); [NWS WMO heading meaning](https://www.weather.gov/tg/headef).
- [Locked synthetic route-confirmation protocol](https://github.com/leonmarienga/ML-thesis/blob/3b1e104c2617ed241391c3e164c730493828df55/research/route_confirmation_budget/PROTOCOL.md); [route-confirmation results, code and exact ledger](https://github.com/leonmarienga/ML-thesis/blob/a7795f9bc1db4950433715a5841948aed2d8715b/research/route_confirmation_budget/REPORT.md).
- [Executed archive reproduction notebook](https://github.com/leonmarienga/ML-thesis/tree/1348f09b1a9e455f7102000da09e89873558e4d2/research/manuscript_hydrology/expanded_notebook) verifies selected funding, Saint Helena discharge, and fictional road-notice evidence on 61 pinned files. It does not replay the later HADS or limited-confirmation checks or retrain models.

## Appendix L Decision-time evidence and allocation under uncertain arrivals

This appendix extends RQ2, RQ4 and the methods for RQ5. It does not revise the frozen RQ1 benchmark, use reserved FY2025 funding outcomes or estimate a participant effect.

### L.1 Provenance before numerical validation (RQ2)

A usable decision-time feature requires more than the observation timestamp. For each record retain its variable and units, station or spatial support, physical observation or forecast-valid time, edition, documented issue times, and separately evidenced receipt time. For a decision at cutoff $t$, authenticated availability requires a matching edition and documented receipt at or before $t$, as well as compatible units, datum and support. When receipt is absent, the record is ineligible for that claim. A separate sensitivity can substitute the latest documented edition label for receipt, but must call the result label-time reconstruction. A forecast's valid time may legitimately be in the future; its issue and receipt may not.

**Florence (2018).** The NHC archive and an separately archived feed match on the text of two editions of the same product. The first edition pairs 11:00 physical time, 11:01 WMO heading and an 11:05 UTC body label; the second pairs 11:15, 11:34 and 11:35. Across six fixed cutoffs, a join on physical time admitted the newer edition before its issue label at 11:04, 11:20 and 11:34; a join on WMO time did so at 11:04 and 11:34. At 11:34 the premature switch changes confirmation status and reported direction despite no change in displayed wind speed or pressure. A numeric equality check alone would miss the leak. The later best track is a revised evidence product, not an input available to either bulletin. Neither archive establishes first receipt. [Edition matching, fixed cutoffs and replay](https://github.com/leonmarienga/ML-thesis/blob/002c11b9eda87f3e97cfbfffc3be9379d3be43cf/research/followup_20261128/florence_clock/REPORT.md).

**Saint Helena (February 2024).** Five archived bulletins supply 545 hourly **stage forecasts** across overlapping valid times for the same event, not 545 independent forecast tests. Three graphics carry posting labels that match internal generation time; bulletin display follows by 4, 8 and 5 minutes. The first matching bulletin has a 16:10 WMO heading, more than four hours after the nominal 12:00 bucket; its first valid forecast is 17:00 UTC. The product is not the earlier discharge CSV and its existence does not validate the timing of that CSV. A separate same-gauge witness joins 18 exact slots: approved NAVD88 elevation minus approved local gage height is 191.33 ft throughout, while archived HADS stage is 0.07 ft higher than approved local stage throughout. This difference is observed in one window, not a transferable correction, and the forecast vertical datum is not certified. Later approved observations cannot be substituted for what a decision-maker knew at issuance. [Bulletin decoding and clocks](https://github.com/leonmarienga/ML-thesis/blob/2cfd73da5f8dc427736daab2730eeebda916d627/research/streamflow_vintage/rvf_bulletin/REPORT.md); [datum and vintage witness](https://github.com/leonmarienga/ML-thesis/blob/cd4b5b8cfa95b7fb55374d0cbb4ae137302d8043/research/streamflow_vintage/shec1_datum/REPORT.md).

**Garissa (April–May 2024).** The original road vector contains 64 records, of which 63 fall in a second, geographically distant cluster. The single record overlapping the local water *envelope* is multipart; that screening step neither verifies flooded road length nor determines passability. The separate building layer is April, not May, and all 3,440 date fields are malformed. The May water geometry fails topology validation and its stored area (24.4534 km²) differs from the approximate map figure (22 km²); neither is adopted as a recalculated total. The plausible Sentinel-2 tile uses different datatake and tile sensing timestamps. Original analysis support and the exact scene used remain unverified. The April and May map figures therefore cannot establish recession, and none of these layers measures actual humanitarian demand. [Layer identities, dates, geometry and independent raw-file checks](https://github.com/leonmarienga/ML-thesis/blob/7129fe0751a9fc8066ad0052204491b1152403c0/research/followup_20261128/garissa_provenance/REPORT.md).

### L.2 A shared single-dispatch outcome (RQ4 and planned RQ5)

Use integer shipments $x_{kz}$ for commodity $k$ and zone $z$, demand $d_{kz}$, and in-horizon arrival fractions $a_{kz}(w)$ in evaluation world $w$. Feasibility checks shipments against stock, route cargo capacities and handling capacity and checks realized delivery against demand without clipping. Let $s_k>0$ be prespecified service-point weights. These are an explicit normative choice, not a claim that physical commodity units are interchangeable. The primary outcome is

$$
f(x,w)=\min_{z:\,\sum_k s_k d_{kz}>0}
\frac{\sum_k s_k x_{kz}a_{kz}(w)}{\sum_k s_k d_{kz}}.
$$

Count inaccessible zones with positive need in this minimum. An infeasible submitted plan is scored zero and tagged with its reasons; an unsubmitted, timed-out or withdrawn plan receives no score. Retain these states separately in study reporting. The scorer does not authorize retention of withdrawn records. An all-zero-demand case is invalid. The secondary outcome is total weighted delivery, not proof of beneficiary-level effectiveness.

An explicit rational reference agreed with the scorer on 1,536 fictional plans. Under known arrivals, the allocation comparator searches candidate service floors; at each floor it tracks resource usage by cumulative shipments per commodity, retaining the best continuation-compatible state. It then maximizes weighted delivery, minimizes units shipped and resolves remaining ties deterministically. It matched exhaustive scoring and plan selection in 66 fictional cases. A separate constructive bound certified a floor of 5/12 and 42 delivered units in a three-commodity, eight-zone case, not its final tie-break. In a hard closure, all feasible plans have a zero least-zone score; a secondary objective distinguishes delivery to reachable zones from sending nothing. These are reproducibility findings for a bounded integer model, not evidence of optimized vehicle routing in the field. [Scorer and exact microcases](https://github.com/leonmarienga/ML-thesis/blob/0692774b2603dd2d608f1bfdead67d78efa1651f/research/followup_20261128/rq5_common_score/REPORT.md); [factorized comparator and independent bound](https://github.com/leonmarienga/ML-thesis/blob/514ddba0cfac4f7e923de66a4c108453d99f7ac5/research/followup_20261128/rq5_common_score/DP_REPORT.md).

### L.3 Distribution-level and worst-world allocation are different objectives (RQ4)

For a fixed shipment and fixed positive demands, each zone's service is linear in arrivals. The minimum across zones is concave, so replacing arrival fractions with their averages can overstate that plan's expected least-zone service. It can also change which plan is preferred. We distinguish $\max_x \mathbb{E}_p[f(x,W)]$ (declared distribution), $\max_x\min_w f(x,w)$ (worst world), and $\max_x\min_{p\in P}\mathbb{E}_p[f(x,W)]$ (probability ambiguity). All non-oracle plans fix $x$ before the realized world is revealed. Probability ambiguity is not the same as minimizing over individual physical worlds.

The factorial test crossed four stock levels, two delayed-zone arrival fractions and three declared probabilities, giving 24 fictional information packets. Six rules were scored in two worlds each (288 evaluations). The scalar independent verifier enumerated integer plans and matched the ledger. These counts describe repeated controlled scenarios, not independent historical disasters.

**Table L1.** Equally weighted packet summaries. Coverage is a percentage of the stated need in the least-served zone; delivered units are the synthetic commodity. Each column averages the indicated packet-level functional, not a pooled field statistic.

| Rule | Expected coverage at declared probabilities | Worst-world coverage | Expected delivery |
| --- | ---: | ---: | ---: |
| Full-arrival assumption | 13.05% | 11.72% | 4.260 |
| Mean-arrival plug-in | 15.56% | 11.07% | 3.907 |
| Direct expected minimum | 16.09% | 9.38% | 3.800 |
| Worst-world minimum | 13.05% | 11.72% | 4.260 |
| Probability ambiguity | 15.08% | 11.72% | 3.990 |
| World-known oracle (unavailable) | 18.75% | 18.75% | 3.375 |

The direct expected-minimum rule changed ten plans and improved the declared objective in six of 24 packets, tying the remaining 18. Its worse average worst-world result and lower expected total delivery matter: optimizing one objective does not improve the others. The ambiguity rule guaranteed 14.06% on average under its interval $P=[0.5,0.9]$; with a reversed true probability of 0.1 and no reoptimization, it lost to the frozen full-arrival rule in all 24 packets (12.19% versus 15.94%). These differences depend on constructed probabilities and constraints. The world-known oracle is a diagnostic upper bound on the primary within each world, never the AI-only comparator. [Locked protocol, exact fractions and independent verification](https://github.com/leonmarienga/ML-thesis/blob/1b07618454a0d8087dba78f1bf706b3e03ab7845/research/followup_20261128/rq5_common_score/UNCERTAINTY_REPORT.md).

### L.4 Consequence for the thesis and prospective evaluation

The empirical finding is about provenance: records with the same hazard, site or displayed values can disagree in edition, timing, datum or spatial support. The simulated finding is about objective choice: better expected service can coincide with a worse adverse-world outcome, and robustness is conditional on the stated uncertainty set. Neither finding justifies an operational funding or allocation recommendation.

A prospective human-only, AI-only and hybrid comparison should expose the same information and constraints, reserve realized arrivals for the evaluator and freeze objective, case bank and advice rule before collecting data. A comparable no-advice second look is necessary to isolate the benefit of advice from an additional revision opportunity. Later initial choices within a hybrid session may already reflect earlier AI advice; they are not a human-only arm. No participant data, ethics approval, independent human effect or field validation is supplied here. The shared scorer is an implemented candidate, not integrated into a qualified trial application.

## Appendix M Rainfall response and early-action implementation evidence

These experiments and records extend RQ2, RQ4 and the design of RQ5. They use distinct data and endpoints. None is evidence of independent skill for funding prediction or of an AI-assisted effect on people.

### M.1 Observed-rainfall response at one gauge

The [pinned station study](https://github.com/leonmarienga/ML-thesis/blob/2266ea9649b569eb254777deb1586a063c9fdb0b/research/followup_20261128/camels_desmond_diagnostic/REPORT.md) fixes 76007 Eden at Sheepmount in CAMELS-GB v2. It fits a geometric recession and two rainfall-forced candidates on the same 299 complete winter training days, leaving 2011 unused. Each evaluation day starts with the midnight archived discharge and produces 23 predictions without updating from later flow; the rainfall inputs, however, were subsequently observed. The fitted rule carries last predicted flow with coefficient 0.99 and adds a rainfall term. Its rain coefficient is separately calibrated for each input product. It is not a forecast using information available at midnight.

**Table M1.** Mean trajectory absolute error in mm/h by same-station evaluation group. All methods use the same complete days. The five Desmond trajectories are one named storm, not five independent events.

| Group | Complete / designated days | Persistence | Dry recession | CEH-GEAR | GRaD-GB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2012 | 89/90 | 0.04286 | 0.04034 | 0.03590 | 0.03635 |
| 2013 | 88/90 | 0.05206 | 0.04811 | 0.04519 | 0.04467 |
| 2014 | 88/90 | 0.04965 | 0.04705 | 0.04092 | 0.04135 |
| Desmond | 5/5 | 0.39423 | 0.38512 | 0.31071 | 0.32667 |

Both rainfall inputs improve average errors against dry recession in these date groups. For Desmond, either wins only three of the five days. On 5 December they find the correct hour within the evaluated day (the last hour) while still misestimating peak magnitude. This boundary agreement cannot identify the native flood-peak time. An archived discharge quality flag is not proof of an accurate high-flow rating. The [score ledger and independent numeric check](https://github.com/leonmarienga/ML-thesis/blob/2266ea9649b569eb254777deb1586a063c9fdb0b/research/followup_20261128/camels_desmond_diagnostic/summary.json) reproduce the 1,080 date-by-model rows from the exact archive. It is not an independent catchment test. Contains data supplied by UK Centre for Ecology & Hydrology, British Geological Survey, Environment Agency, Natural Resources Wales and Scottish Environmental Protection Agency.

### M.2 Why forcing and water-balance assumptions matter

In the [synthetic coefficient-transfer test](https://github.com/leonmarienga/ML-thesis/blob/0d2379f61c259564746295a8cacc77c998c8b1b1/research/synthetic/reservoir_transfer/REPORT.md), an adaptive training-only switch rejected severe linear mismatch but accepted harmful transfer in three of eight repetitions with four locally labeled nonlinear episodes. The positive control shares the training simulator's mechanism. Neither finding validates transfer to real catchments. The [second fictional experiment](https://github.com/leonmarienga/ML-thesis/blob/bddffe63ea8f88f1dafa83cbf24d04141c1dbb59/research/synthetic/reservoir_constrained/REPORT.md) instead tests positive release and an observable storage budget. It compares two constrained release fits and a sequential projection of ridge forecasts against ordinary ridge and source-centered ridge. The truth mechanisms include a positive control, saturating release, two distinct stores, and inflow omitted from predictor inputs. Each cell contains ten differently seeded repeats, with 48 held episodes per repeat.

**Table M2.** Mean trajectory error in normalized water units. The bound applies to any predictor required to stay within the observable budget; it is not an error estimate for an actual catchment.

| Mechanism | Forcing | Local ridge | Projected ridge | Fixed prior | Constrained linear | Constrained storage | Budget lower bound |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Linear | nominal | 0.04709 | 0.04698 | 0.00921 | 0.00350 | 0.00629 | 0.00000 |
| Linear | shifted | 0.08500 | 0.08451 | 0.01769 | 0.00700 | 0.01599 | 0.00000 |
| Saturating | nominal | 0.05906 | 0.05871 | 0.06871 | 0.04850 | 0.02424 | 0.00000 |
| Saturating | shifted | 0.15055 | 0.14937 | 0.21717 | 0.12397 | 0.05504 | 0.00000 |
| Two stores | nominal | 0.05159 | 0.05137 | 0.05394 | 0.09597 | 0.09336 | 0.00000 |
| Two stores | shifted | 0.12257 | 0.12194 | 0.09261 | 0.17108 | 0.16293 | 0.00000 |
| Unmetered inflow | nominal | 0.19831 | 0.50163 | 0.30203 | 0.52344 | 0.52680 | 0.46592 |
| Unmetered inflow | shifted | 0.45870 | 0.63619 | 0.24353 | 0.52967 | 0.56121 | 0.43203 |

For any trajectory constrained to release at most the measurable starting stock plus incoming water, the mean absolute error is at least the amount by which total true flow exceeds that supply, divided by the number of steps (or zero if it does not exceed it). This is a conditional algebraic bound, not field uncertainty. In the shifted unmetered regime even the lower-error prior exceeded the observable budget in all 480 episodes. The intended implication is to check the physical inputs and mechanism, not to remove physical constraints universally.

### M.3 A trigger can authorize action without making it feasible

The [Salima documentary case and exact accounting check](https://github.com/leonmarienga/ML-thesis/blob/4e905b176af0ee70b5a80dd7312d8478d8751d22/research/followup_20261128/malawi_salima_trigger/REPORT.md) separates the written trigger and its reported satisfaction from choosing a location and delivering an intervention. The January notice describes Salima's local saturation as a reason for priority among severe-risk districts. The later operational report describes water-level trends, gives a different trigger-date label (7 January rather than 5), and reports that the 1,000-household cash plan reached zero. Time, unfinished readiness, registration and provider-deposit requirements constrained implementation. The case does not identify an exact forecast receipt, causal effect, or a comparable independent flood outcome. The proposed decision trace should preserve these fields, including genuine unknowns, rather than marking a district simply approved or overridden.
