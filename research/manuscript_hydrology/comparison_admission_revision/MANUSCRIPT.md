# AI-Assisted Decision-Support Framework for Disaster Relief Resource Allocation Under Uncertainty

Leon Marienga | MSc Computer Engineering | European University of Lefke | Evidence units and validation revision, 10 December 2026 (source draft; not formal submission)

*11 December 2026 source update: Warning, Obligation and Comparator Evidence. This is a separate working successor to the sealed supervisor-review edition shown in the baseline line above. It does not replace that package.*

*12 December 2026 source revision: Flood routing, facility siting and shipment evidence. This separately versioned text updates Chapter 2, Section 5.12 and the references. The sealed 84-page supervisor-review package and its metrics remain unchanged.*

*12 December 2026 source supplement: Obligation and route-receipt clocks. Sections 4.31, 5.12 and 6.5 incorporate the next verified evidence. The sealed supervisor-review files are not replaced.*

*12 December 2026 source supplement: Bellinge inlet-level evidence. Sections 3.31, 4.31, 5.1 and 6.5 distinguish an archived precipitation label from information available at a decision, and retain the negative short-horizon result. The sealed supervisor-review files are unchanged.*

*13 December 2026 source supplement: Controlled synthetic runoff. Sections 3.32, 4.32, 5.1 and 6.5 add evidence on storm timing, peak transfer and recession. The sealed supervisor-review files are unchanged.*

*13 December 2026 source supplement: Incomplete funding outcomes and paired interval coverage. Sections 3.30, 4.30, 5.2 and 6.5 add audit and replay evidence. The sealed supervisor-review files are unchanged.*

*13 December 2026 source supplement: Forecast window and paired receipt evidence. Sections 3.33, 4.33, 5.12 and 6.5 distinguish forecast vintage, observation support and the evidence needed to rank simulated allocations. This source update does not replace the sealed supervisor-review files.*

*21 December 2026 source supplement: Independence, specialist transfer and comparator identity. Sections 3.46, 4.46, 5.36 and 6.13 extend the source; the sealed review package is unchanged.*

*21 December 2026 source supplement: Matched evidence, review time and band resolution. Sections 3.47, 4.47, 5.37 and 6.14 extend the six-chapter working source. The sealed 108-page review edition has not changed.*

## Abstract

Disaster relief decisions must often be made before the extent of damage, available resources or unmet needs is known. Historical government obligations provide a record of administrative action, but not a direct measure of need. This thesis develops a research framework that keeps those quantities separate. It reconstructs a historical FEMA Mission Assignment benchmark, evaluates whether physical and administrative evidence improves forward obligation prediction, and compares relief allocation policies in simulations informed by household survey evidence. The frozen six-band benchmark reproduced 830 correct classifications in 912 cases (91.01%); the reported amount overlay reproduced mean absolute error of $5.015 million. These are retrospective reconstruction results: the final historical routing includes rules whose eligibility used the held record's true obligation amount. In a matched forward comparison of 376 declarations, additional hazard linkages improved raw accuracy but reduced balanced accuracy, with no clear improvement in dollar error. An exploratory 20× weighting strategy reduced high-obligation error on an examined signed-action cohort, but its uncertainty and false alerts limit use. The coastal hybrid did not consistently outperform its real-data baselines. In 48 simulated transport scenarios, a geographic service floor reduced the worst geographic shortfall at the cost of coverage in the highest-vulnerability zones. The principal contribution is a reproducible process for testing these components and withholding claims when timing, measurement or independent validation is inadequate. The evidence supports use as a research and scenario-comparison framework, not as an operational allocation system.

**Keywords:** disaster relief; FEMA Mission Assignments; chronological validation; prediction uncertainty; humanitarian logistics; decision support.

## Contents

- [Abstract](#abstract)
- [Chapter 1 Introduction](#chapter-1-introduction)
- [Chapter 2 Literature and conceptual framework](#chapter-2-literature-and-conceptual-framework)
- [Chapter 3 Methodology](#chapter-3-methodology)
  - [3.35 Align the evidence with the intended decision](#align-the-evidence-with-the-intended-decision)
- [Chapter 4 Results](#chapter-4-results)
  - [4.36 New evidence boundaries and structural sensitivity](#new-evidence-boundaries-and-structural-sensitivity)
- [Chapter 5 Discussion and limitations](#chapter-5-discussion-and-limitations)
  - [5.26 What the additional evidence justifies](#what-the-additional-evidence-justifies)
- [Chapter 6 Conclusion](#chapter-6-conclusion)
  - [6.6 Scope after the additional source and prototype checks](#scope-after-the-additional-source-and-prototype-checks)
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

- [Appendix N Physical verification: terrain, time and observed quantities](#appendix-n-physical-verification-terrain-time-and-observed-quantities)

- [Appendix O Map vintages, rare-event priors and joint route access](#appendix-o-map-vintages-rare-event-priors-and-joint-route-access)

- [Appendix P Decision units and admission](#appendix-p-decision-units-and-admission)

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

- **T24.** Synthetic severity-proxy calibration under prevalence and measurement shift
- **T25.** Follow-up evidence checks and their interpretation limits
- **L1.** Simulated allocation at declared and adverse arrival distributions

- **M1.** Observed-rainfall response reconstruction at Eden at Sheepmount
- **M2.** Synthetic budget and mechanism mismatch

- **N1.** Controlled same-bed hydraulic comparison at the two native probes

- **O1.** Expected least-zone coverage under fixed marginal route access

- **P1.** Fixed review quota: distinct episode hits at two dependence endpoints

- **T32.** Paired funding bounds, dated warning and obligation evidence, and independent prototype replays

- **T33.** Record identity, verified receipt, transactional state and instrument range

- **T42.** Exact historical band matches for the workbook forest
- **T43.** Selected source-admission and model stress-test results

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

Flood-access studies link physical conditions to decisions in different ways. Kountouri et al. (2026) applied two-dimensional HEC-RAS simulations in the Garyllis basin, Limassol, with synthetic storms for three return periods. For the 1,000-year design case, they combined modeled hazard with exposure and vulnerability, screened public shelter candidates, and recommended evacuation paths that followed traffic directions and avoided high-risk areas and riverbeds. Site visits checked the candidate shelters; the study did not demonstrate vehicle passage on those routes during a flood.

Alabbad et al. (2024) used inundation maps, river-gauge stages and a directed road network to examine access in Cedar Rapids and Charles City, Iowa. Their bridge rule compared modeled water elevations with estimated deck heights where applicable. Shortest-path analysis tested how access to amenities changed, and a p-median model chose locations for a specified number of emergency facilities. The case studies estimate accessibility and explore facility placement under modeled road closures. They do not count relief shipments received by households.

The allocation analysis in this thesis asks a narrower question: how should limited stock be divided when route access and timely receipt are uncertain? It keeps reported access, vehicle eligibility and the modeled physical road state separate. An inundation map can support a hypothesis about access, and an agency notice can establish what was reported for a given class of vehicle. A dispatch record or a verified delivery is needed to evaluate a shipment. These studies therefore inform the framework's inputs and candidate actions without providing a common performance benchmark.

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

### 3.12 Physical verification on compatible supports

The study uses a constructed hydraulic case to test whether a reduced model retains wetting history, with a separately published full solver as a comparator. It checks underlying terrain, boundary conditions and native probe cells before comparing time series. A separate source audit tests whether archive issue times, observed extent and nominal forecast windows can actually establish the measurement and time support needed for decision use (Appendix N).

### 3.13 Archived map revisions and synthetic dependence tests

Appendix O applies the same evidence separation to three settings. The earthquake comparison holds the provider's product code and four geographic probes fixed while changing only the selected archive edition, with both bilinear and nearest-node extraction. The resulting changes describe the products, not changes in actual shaking. A fictional rare-event experiment instead averages Brier loss exactly over possible training counts and an independent future outcome, comparing a weak reference with fixed and limited source borrowing. A separate fictional dispatch holds both marginal route-open probabilities fixed but varies the probability that both routes open; it compares plans selected under independence with plans selected to protect worst expected least-zone coverage. Each design uses its own denominator and scope.

### 3.14 Admission, decision units and the timing of decisions

The RQ2 evidence gate distinguishes the time when a product was issued, the physical period described, its archived edition and receipt by the decision process. Verification of a crest forecast requires the same site, quantity, period and historical vertical reference. A modeled discharge reconstruction conditioned on observed stage has a different information set. The protocol excludes any correction that requires a future observation from the same-time comparison, even if it can legitimately be used to reconstruct a series after the event.

A declaration is the RQ1 funding target; a distinct episode may instead be the unit of a review decision or calibration guarantee. Specify both if both inform decisions, freeze the grouping before assessment, and do not estimate within-episode dependence from marginal probabilities alone. For allocation, define which decisions precede uncertainty and which may respond to it. In the fictional prepositioning extension the stock placement is fixed before demand and hub access are known; dispatch is then reoptimized under the stated information. For the proposed human–AI comparison, retain assigned units and report missing submissions separately from observed zero scores. Appendix P defines the associated diagnostics.

### 3.15 Separating acquisition, verification, and delayed actions

The forward funding frame uses date and declaration type before examining amounts, then groups records by incident and retains separate administrative, documentary and receipt clocks. The coastal audit compares a fixed gauge and fixed windows across distinct episodes, without substituting one cadence or product for the other. A forecast edition requires a numerical run and a timestamp appropriate to the intended decision; plotted comparisons with later adjustments do not qualify for arrival-time evaluation.

The fictional follow-up evaluates two different uses of verification. A staged screen receives a flag and chooses another case within the same workload; a fixed-size audit samples unalerted episodes uniformly without replacement to bound otherwise unknown misses. The allocation model acts before demand is known and can reserve stock for a second action after a limited report. It compares this option with immediate dispatch and caps in-horizon service at demand. Policy fitting in the constructed demand law and fixed-policy evaluation under a shifted law are kept separate. Appendix Q records the evidence scope and units.

### 3.16 Transfer and comparison gates

Episode adjudication is an outcome-blind metadata overlay. A conservative link prevents records from entering separate splits; a composite declaration cannot be split into separate obligations without source support. The gust comparison first checks forecast product status and valid-time support against the observation cadence. No score is created for incompatible support. In the conceptual runoff experiment, both estimators use the same invented rainfall and wetness. The low-fidelity simulation enters as a fixed offset on the log-one-plus peak scale; an intercept-only correction and the unadjusted simulator control for simpler uses of the same prior. The target generator uses parallel stores and conserves water. To test robustness without target fitting, hold paired synthetic inputs fixed while changing either the loss mechanism or routing, then compare on the same held storms. For the planned study, each scripted regime starts from the same stock in a separate rollout, and only feasible final shipments deplete its own inventory.

### 3.17 Fixed denominators, identification bounds and decision objectives

A prospective monetary comparison fixes the independent episode roster and both predictions before verifying the common target. Average the candidate-minus-baseline absolute error first within episode, then across episodes. The row difference is monotone between the two predictions and flat outside them, so a wholly missing target contributes a difference between minus and plus the prediction gap. If a logically certified envelope bounds that same target and vintage, its endpoints narrow the interval. This is a finite-roster identification interval, not sampling uncertainty; exact-only summaries use a different denominator. A prespecified screening stratum cannot depend on the unseen target.

Physical admission also requires a consistent station identity, deployment period, datum, quantity and availability. The Ahero audit compares the encoded warning and regional gauge documentation without assuming a matched observation at the bridge. The conceptual distinction is the same as in the two-store sensitivity: an observable can fit more than one internal mechanism. A threshold from a plotted upstream gauge is not a substitute for a local measured series.

The reserve-location fixture prepositions fixed stock before two possible demand surges, then dispatches with the realized demand revealed. Each marginal is held at one half, and only the probability of simultaneous surges changes. The offline prototype presents expected shortfall, worst-case loss and worst-case regret separately. In the independent paired human-only versus hybrid design rehearsal, a positive descriptive mean is distinct from a robust randomization decision. For the prespecified one-sided exact sharp-null test with fair paired assignment, increasing any signed pair difference cannot increase the tail count. Valid completion bounds can therefore give an upper p-value without imputing an unobserved score. AI-only remains a separate descriptive benchmark, not a third randomized human arm.

The fictional RQ4 reporting experiment varies the joint law of a missing request and a closed route while preserving their marginals. A policy maps three observed states (no request, a request for three crates, or a request for five) to an integer shipment of zero to four crates. It cannot use hidden need or realized route access. In each of eleven dependence settings, evaluate all 125 deterministic mappings using the expected minimum true-need coverage plus weighted useful deliveries. Compare the nominal law, the largest worst-law expected utility, and the smallest worst-law regret against a law-specific optimal mapping. The robustness comparisons evaluate both reporting strata under the same law. The fixed mapping's expected utility is affine in their joint probability, and its regret is convex, so the interval endpoints suffice for worst-law checks.

### 3.18 Geographic support, survey clocks and explicit service minima

For each candidate observation, record the documented issue time, database snapshot time, and recipient availability separately. A present-day identifier establishes a lookup key, not continuity of geography or availability. Compare documented start and end locations before treating a reported section as the full track. Public issue time is a documentary lower gate; decision-time use still requires evidence of access within the relevant setting. Identifying an assignment number similarly locates a record without establishing a signed monetary amount, its comparable accounting horizon, or the date it became known.

The synthetic swath comparison evaluates missing-location MAE and peak error separately on disjoint base profiles under three shape regimes and two anchor masks. The allocation stress test fixes total load, route marginals and each zone’s two-crate allocation. In percentage points, joint route success j is bounded below by max(0, p + q − 100) and above by min(p, q). Expected unmet volume is identical across the three recipient plans. Compute both zone-specific and joint thresholds and report the entire extent of joint service across this dependence range, not only one nominal scenario.

### 3.19 Joint route failure, episode aliases and the tabletop comparison

A relief network may offer two geographically separate routes with overlapping failure causes. For the two-zone fictional dispatch, keep one unit per zone and no rerouting after departure. Write $b$ for bridge opening, $a$ and $c$ for feeder success conditional on the bridge opening, and $d$ for the detour's marginal success. The shared plan's joint service probability is $bac$. For the alternative that assigns the high-priority shipment to the detour, compare $bcq$ where $q$ is detour success conditional on bridge opening. The illustrative model assumes conditional independence of feeder and detour outcomes within the bridge state. Vary conditional detour success during closure while holding $d$ fixed; report expected coverage, neither served and both served. Agency notices are checked by date, direction, vehicle and segment, but they do not estimate $b$, $d$ or $q$.

For a future monetary evaluation, use the confirmed episode graph to reject overlap between fit or calibration and held cases. Add possible links, including unscored outside-frame aliases, to quarantine any further held case that could be linked to fit or calibration. Bound the remaining held episode count using the confirmed and augmented graphs. This controls overlap only within the reviewed manifest; it does not certify signed monetary comparability, decision-time features or independent population coverage.

For the proposed tabletop comparison, offer both human arms the same initial decision and final review window. Only the hybrid arm may receive advice after the initial decision is locked, and both human arms must use the same evaluator. A timed-out session has no numeric outcome; an infeasible submitted plan is distinguishable and may score zero under the prespecified rule. A separate deterministic AI-only run remains a descriptive comparator, not a third randomized human arm. The application tests use fictional context and are not a deployment.

### 3.20 Warning windows, independent dispatch decisions and accounting scope

Five follow-up checks use separate evidence units (Table V1). The synthetic flood test holds the forcing path fixed and shifts a volume-conserving response by one, three or five hours. Peak flow is evaluated across the whole toy hydrograph, but a warning target is the occurrence of a threshold exceedance within six or twelve hours after issue. Under the stated loss model an alert costs a fixed amount and fully avoids one unit of missed-event loss. The nominal mixture, a single lag, uniform mixture, bounded policy and known-distribution lower bound separate representation of uncertainty from the decision made at a given cost.

The authentic same-gauge pilot aligns hourly NOAA forecast stage and quarter-hour USGS approved local stage using the bulletin WMO heading as a clock proxy. It considers only samples strictly after heading up to the end of the window. It does not interpolate crossings, transform discharge to height or use approved backfills as contemporaneous features. The separate 2023 observation-only witness is selected using an already published crest. It tests that the sampling and bracketing code can find a positive, not forecast skill.

The Nashville follow-up fixed the January–March 2022 calendar window at USGS gauge 03431500 before retrieval and froze the matching bulletin roster before obtaining the approved stage series. The analysis used exact half-hour local gauge heights in feet against a fixed 40-ft level and left missing slots unfilled. A secondary check compared observations quoted in the advisories with the approved archive at the stated sample times, separately from the bulletins' forecasts. The Stawamus check paired the original regional bulletin's civil-clock interpretation with a separate UTC discharge series at WSC station 08GA076. A corroborated issue-clock conversion does not identify the observation the author used or show when the bulletin reached a decision-maker.

In the two-packet fictional tabletop the AI-only comparator maximizes minimum coverage across all positive-need zones using the frozen integer scorer, then total useful deliveries, then lower shipment counts and a fixed tie-break. It reads the current packet and its own stock only. A distinct future-informed calculation is an upper bound, not another deployable option. The follow-up reservation comparison chooses first actions under fixed distributions over later route access. It measures first minimum coverage, first useful volume and weighted two-packet service separately. The funding audit uses document references and data-category exclusions rather than reconstructing federal obligations from estimated state shares.

Two additional gauge checks kept the warning archive and stage inputs separate. Cedar Rapids (USGS 05464500) used January–March 2022 as a fixed-calendar negative control; Skagit near Mount Vernon (USGS 12200500) used 13–19 November 2021 UTC, end-exclusive, as a selected positive control with publicly known crest context. For both, the warning roster was frozen before requesting stage. Retain approved local stage on the half-hour grid and at its native timestamps, omit qualified and missing samples, and compare brackets without interpolating. The Skagit annual peak and nearby surveyed elevations are source comparisons, not replacements for continuous samples.

### 3.21 Fixed rainfall support, accounting vintages and durable review

The [Ahero archive comparison](https://github.com/leonmarienga/ML-thesis/blob/44bff24dd4b39a1ab9b58057d9e2a5c9ad2d1390/research/authentic/ahero_sampling_support/rain_archive/REPORT.md) uses one retrospectively selected March 2026 flood episode. Before reading rainfall values, fix the native drainage mask around a modeled outlet near Ahero Bridge, the nominal March 18 and 19 forecast cycles, and their March 21 and 22 valid-date labels. Weight each precipitation cell by its intersection area with the same 2,956.09 km² footprint. Compare the daily values and sum across the two days only when all eight rasters cover that footprint. The footprint is a modeled proxy, not a surveyed basin boundary or a measurement of river stage. The final satellite-disaggregated (SAT) and reanalysis-disaggregated (RNL) references distribute the same five-day total differently, so they are sensitivity references rather than independent ground truths.

The [release-clock screen](https://github.com/leonmarienga/ML-thesis/blob/c6c26f7b666798240ba6db2f26aa937c1b499e9b/research/authentic/ahero_sampling_support/issue_clocks/REPORT.md) separates forecast cycle and valid date from original publication. Admit decision-time availability only when the exact version and forecast surface can be linked to an independently timed receipt or publication. Similarly, for historical funding, record the reporting date, signed action date and posting or revision date separately. An obligation comparable to the thesis endpoint requires authenticated declaration, assignment and action identifiers together with a complete signed posting history through the fixed horizon. A later report about a prior event is not a substitute for either clock.

The new RQ5 fixture exercises a single two-zone decision with a fixed clock, the pinned scorer, and independent unaided and hybrid contexts. The [SQLite adapter](https://github.com/leonmarienga/ML-thesis/blob/91719b5b28074e1ed53d3fc1920c063a14436d1c/research/followup_20261128/rq5_storage_gate/REPORT.md) commits a scored or unscored outcome together with the associated write receipt when there is one. A repeated write with the same case, request ID and canonical payload returns its previous status; a different payload for that ID is refused. The [in-process request harness](https://github.com/leonmarienga/ML-thesis/blob/adbc693581f7d60c60cb338f8efdf30cbfc3606b/research/followup_20261128/rq5_storage_app/REPORT.md) checks the phase and advice boundary. An isolated Chromium client then sends the same requests through that handler, with elapsed time and fictional arm supplied by the harness rather than by the page.

### 3.22 Observation identity, calibration support and useful delivery

The Montpelier verification pairs the original guidance and local warning with approved USGS gauge heights at the exact times and in the original units. The [native-sample comparison](https://github.com/leonmarienga/ML-thesis/blob/fef3fafc1accf887e809e3a064717b6b65b471a5/research/streamflow_vintage/montpelier_stage_keys/REPORT.md) treats a rounded label, an approved archive value and a value used by a forecast as different records. The [offline eligibility guard](https://github.com/leonmarienga/ML-thesis/blob/546355e4166ea4ecd838b92a7b2a94e9598debbb/research/prototype/montpelier_vintage/REPORT.md) also requires the specified observation version and evidence of receipt for that recipient by the decision cutoff. A time that falls before the cutoff is necessary but insufficient. This reconstruction does not estimate public warning lead time.

For the [synthetic coverage study](https://github.com/leonmarienga/ML-thesis/blob/9c0c23138d49e2b7688326a66300c651478bbca9/research/synthetic/proxy_calibration_shift/REPORT.md), give each calibration episode one continuous residual. Compare a pooled upper rank and separate proxy-stratum ranks, with and without a pooled fallback when a stratum is too small. Changing the severe-episode share leaves the residual law within true severity fixed. The predecision severity indicator can nevertheless change the composition of each observed stratum. Report issuance and coverage separately, including the probability that an episode receives a finite bound and that bound covers the outcome. This experiment compares rank rules, not a density-ratio-weighted correction (Tibshirani et al., 2019).

In a separate [single-dispatch simulation](https://github.com/leonmarienga/ML-thesis/blob/e1c4bced51d8d0c8f03a9a7b64859e72f88986de/research/synthetic/bundle_mix_bounds/REPORT.md), there are three delivery zones, two non-substitutable commodities and no route losses. Each zone has four units of reported aggregate demand; the regional stock equals regional demand for each commodity. Enumerate integer shipment plans and every compatible local demand mix. Score each commodity only up to its own local demand, then report useful units system-wide and in the least-served zone. An exact local commodity report can shrink the set of admissible mixes but does not alter the available stock or create a route.

### 3.23 Versioned evidence, assumption sets and oversight comparisons

Keep the event or valid time, documented issue time, receipt of the exact version and outcome adjudication cutoff separate. An issue-time-only sensitivity changes the decision-time estimand. For financial actions, distinguish a dated estimate or closeout count from a signed posting; the target also requires complete declaration-level coverage and a specified maturity horizon.

For controlled runoff, identify a set instead of estimating a unique fast-path share. Nonnegative initial fast and slow masses, a forcing interval and bounded errors in early flow constrain a polygon. Use a common post-observation cutoff and target bins for all comparisons; minimize and maximize cumulative future flow over that polygon. Explicitly retain infeasible cases and report width only on the same feasible rows. The resulting set is conditional on the physical and measurement assumptions, not a probability interval. Separately, an episode-level statistical coverage test can require that all prespecified declarations in an independent episode be covered. Lock width, multiplicity, abstention and episode ascertainment rules before collecting outcomes.

Use the same scenario, cutoff, feasibility and arrival rules for initial, offered and final dispatches in the oversight study. Compare full shipment vectors for exact adoption, then measure total service, least-served and vulnerability-sensitive outcomes. Keep pre-existing agreement, equal scores, infeasible offers and missing decisions distinct. A randomized unaided second look should match reconsideration time and information; the fixed automated arm supplies a different comparator. A hybrid before–after difference is not an effect estimate.

### 3.24 Incident clocks, incomplete peak labels and lot-specific fulfillment

The incident record stores a performance interval separately from each administrative action, financial posting, and source receipt. This prevents a retroactively revised task from entering an earlier evidence set. Assignment values, reimbursements, state cost shares and signed obligation changes occupy different fields. Supersession links connect versions without assuming that their amounts can be added.

When a physical peak is only partially observed, let each compatible peak lie in its own interval. Compare two point predictors on the same episode by taking the range of $|y-a|-|y-b|$ over that common interval. The difference is piecewise linear, with a constant upper tail, so it can be bounded even when the peak has no defensible upper limit. Averaging row extrema gives a sharp finite-cohort contrast under the supplied separate bounds. It does not estimate statistical confidence or correct invalid sensor readings. Treat onset times derived from the candidate gauge as dependent evidence when testing that gauge.

In the lot-routing check, a unit counts as usable only if delivery occurs with the stipulated time remaining before expiry. Report dispatched quantity, planned expected usable receipts, worst-zone usable receipts and held stress performance separately. A route that accepts every lot is a structurally important comparator: it can receive the oldest stock without consuming the longest-lived units needed elsewhere.

### 3.25 Baselines for changing perimeters, lot compatibility and repeated decisions

The wildfire checks use two evidence streams from one incident. The first compares the date token in archived bulletin names against the date printed inside, at declared calendar cutoffs. This detects premature inclusion without assuming the printed date is proof of receipt. The second uses the dated interpreted infrared perimeters from [FireBench Caldor v2026.3](https://doi.org/10.5281/zenodo.23383592). It preserves the member clock and stated offset, records the interpretation separately, checks two published time anchors, and compares each target polygon with the immediately preceding observed perimeter. Only time-ordered target pairs are scored, with irregular horizons. The calculation projects to EPSG:5070, repairs invalid polygon components before union, and reports overlap, net area error, additions and removals separately. The same outputs from two geometry readers are a parsing check, not two independent measurements of the fire.

The three-zone lot-routing stress test enumerates feasible nominal lot assignments for both fully compatible and overlapping non-nested cases. With the same expected planning score, one rule prefers larger minimum expiry margin among the lots it sends. Two held delay profiles are used only for scoring. Maximizing worst total delivery across states is treated as a total-service criterion; it cannot stand in for the service of the least-served zone.

The human–AI design rehearsal compares final plans after an equally timed second look. It uses both parallel and crossover assignments in four fixed fictional blocks, scoring the same cases with the same coverage function. The independent AI-only policy is a separately computed descriptive comparator. Let $\tau_1$ and $\tau_2$ be the direct effects in the two fictional periods and let $\kappa$ be the period-two change in the unaided outcome after earlier access to advice. The balanced crossover estimates $(\tau_1+\tau_2-\kappa)/2$ in expectation under this fixture; the parallel comparison recovers $(\tau_1+\tau_2)/2$ because it preserves an unexposed control. In a participant study, the estimand for ongoing access may include learning across tasks and differs from a first-task effect. The rehearsal does not estimate human behavior, washout or power.

### 3.26 Eligibility before measurement or target comparison

An extracted value enters the analysis only when its source edition, observation or action time, scope and target definition satisfy the intended comparison. For wildfire perimeters, distinguish the PDF situation time, satellite acquisition metadata, the vector's linked source row, and delivery or receipt. Matching printed hectare totals are a cross-format check, not a source-ID match. For a fixed lead time $h$, predeclare the target time and tolerance, keep anchors with no eligible observation in the coverage denominator, and apply the same eligibility mask to all methods. An eventual visit time defines a separate retrospective estimand; it is unavailable when the forecast is issued.

The synthetic observation-selection fixture uses 36 factorial cases with two starting radii, two prior rates and three regimes on each of two future days. Score persistence, half prior radial rate and full prior radial rate on the same areal target. If $L_h$ denotes absolute area error and $S_h$ denotes observation at horizon $h$, the complete benchmark estimates $E[L_h]$ while a scored-only archive describes $E[L_h\mid S_h=1]$. In a designed full-support fixture, known-probability reweighting recovers the complete-population expression. It does not identify scores in a stratum that is never observed or with unknown outcome-dependent measurement probabilities.

For fiscal evidence, require the declaration and assignment identifiers, signed transaction history and a comparable target cutoff before assigning a funding band. Aggregate procurement summaries, contract scope, tasks reported as completed and requested service counts remain separate. Counts given as lower bounds cannot be differenced into exact growth, and print publication cannot be read as the date of an original operational receipt.

### 3.27 Units that must be preserved in an evaluation

Four different units determine what can be compared. For physical inputs, a unit is an exact product edition with a named support and decision clock. For obligation targets, it is a signed accounting action linked to a declaration and matured by the prespecified endpoint. For geographic service, a unit is a joint state of needs and physical access: a policy can be evaluated at fixed marginal distributions while the dependence between these variables changes. For an advice study, randomization can occur at the participant level while scenario sampling determines the scope of generalization. None of these distinctions is resolved by adding more rows to a table.

Two fictional tests isolate assumptions. The runoff test compares separate reading bounds with a common-bias model and a difference-only model at the same two-reading cutoff. Subtracting readings removes a constant additive offset but preserves differences in their errors and release-rate assumptions. The allocation test fixes the entire demand distribution and the entire route distribution but varies their coupling. The participant-design sensitivity separately varies the number of paired sessions and the number of independent scenarios. In that example, the variance of average advice contrast is $81/m + 16/N$ when $m$ scenarios have heterogeneous effects and $N$ independent pairs are allocated equally among them. This is a property of that synthetic law, not a recommendation for recruitment.

### 3.28 Day-1, day-7 and day-30 administrative updates

A mission-count update is defined relative to the declaration anchor, a fixed decision cutoff and a named information consumer. The input ledger records the action or status time, document edition, verified channel-specific availability time, declaration scope and stable root mission identifier separately. At each cutoff, count only unique in-scope roots whose eligible editions were demonstrably available by then. Amendments change a root's history rather than add independent missions. Record an observed zero only when the source verifies complete coverage and no roots are present. Retain partial coverage and an unavailable count as distinct states; do not impute either as zero.

For assessment, fix the endpoint for comparable net signed obligations independently of the observation cutoffs. Use the same episode-purged, chronological evaluation roster and outcome definition for an issue-time metadata control, a same-cutoff coverage-only control and a same-cutoff count/type update. Keep every revisit to an episode in the same partition. Freeze the feature list, alert quota and scoring before unsealing any future eligible outcomes. Report the cohort-wide comparison including a specified metadata fallback, then the matched-update subset separately. Coverage by itself can carry signal under a selective reporting policy. Do not train on retrospective operational status, post-cutoff documents or the 143 reserved FY2025 outcomes. With no authenticated action-dependent transitions, this design compares forecast updates, not sequential reinforcement learning.

Keep three questions separate when evaluating the six-band architecture: whether the correct band was selected, whether a large obligation was flagged at all, and how far the dollar forecast missed. The [replayed workbook forest](https://github.com/leonmarienga/ML-thesis/blob/f8c1cf28532c20ca4dabbccdbe30c41498f24984/research/funding_rl/openfema_forest_replay/REPORT.md) excluded each held funding amount from the features and used earlier-year, episode-separated training. Its inputs nevertheless included eventual administrative counts and its training labels were from the final workbook. To estimate early use, fix a decision cutoff and require authenticated feature and training-label vintages. Treat the separate fixed 36-month outcome experiment using received-date screens as a timing proxy, not as an operational validation.

### 3.29 Match the support of evidence, service and comparison

The physical check pairs the same three indirect-discharge reaches across two Ellicott City storms. The benchmark carries the 2016 peak forward as a descriptive reference for each reach; the alternative multiplies that peak by the 2018-to-2016 ratio of three-hour rainfall at one point gauge. No timing prediction or spatial downscaling is fitted. A separate fixture combines river connectivity with local ponding, independently of the observational case. It holds the marginal occurrence of each mechanism fixed at one quarter and varies their joint probability. Evaluate probabilities using Brier loss and evaluate warnings at a fixed 0.5 threshold. Keep separate comparisons for each assumed joint law.

For useful allocation, define the fill of group $G$ as $r_G = \sum_{i\in G}q_i / \sum_{i\in G}d_i$, where $q_i$ is the counted receipt and $d_i$ the positive-demand denominator. The score $\min_G r_G$ depends on the groups. In the four-site, two-depot example, enumerate feasible integer receipts, optimize under each of three district partitions and across all three, and preserve complete sets of ties. Repeat with a fixed site-level floor. The offline audit tests a different layer: reconstruct reported numbers from the actual browser download and the explicit demand, stock and routing assumptions, rather than treating the displayed metrics as inputs to verification.

For the three-arm exercise, distinguish assigned access to optional advice, actual uptake, and a verified final decision. Compare equal-scenario arm scores and preserve the same scenario roster under missingness. With bounded unobserved scores, report the attainable interval of the assigned-arm contrasts without assuming that missingness is random. A separately executed AI-only arm with its own stock and common scoring is the proposed comparator for an approved study. The worked identification fixture instead uses stipulated AI-only scores; it does not run that policy or estimate how people respond.

### 3.30 Compare fixed forecasts on a partly unresolved catastrophic roster

For an independent funding evaluation, freeze the eligible episode roster, predicted amounts, and definition of a final signed outcome before reading any labels. Let the shared final obligation for episode $i$ be $y_i$, with fixed baseline and candidate forecasts $b_i$ and $c_i$. For threshold $t$, the paired tail contrast is

$$
D_t(y)=\frac{\sum_{i:y_i\ge t} (|y_i-c_i|-|y_i-b_i|)}{\sum_i \mathbf{1}\{y_i\ge t\}}.
$$

Both errors use the same amount. When an amount is unresolved, minimize and maximize the numerator separately for each feasible tail count, then divide by that same count; an empty tail must remain undefined. Also report the fixed-denominator whole-roster contrast. The paired absolute-error difference becomes constant above both forecasts, so unbounded outcome support does not by itself require an assumed dollar ceiling. Report these extrema as identification limits, with sampling uncertainty assessed separately. In the fictional test, supports vary independently; a real ledger may impose joint constraints. Neither interim gross amounts nor economic damages establish a lower bound on the final net obligation.

For the separate [paired interval-coverage protocol](https://github.com/leonmarienga/ML-thesis/blob/c1704e5a76e1ada3334ca8123a901722456c23d3/research/synthetic/paired_episode_interval_bounds/PROTOCOL.md), freeze the two sets of closed forecast intervals and keep the same roster. An episode counts as covered only if the method covers every prespecified declaration in it. For each declaration, check which combinations of baseline and candidate coverage are possible for the same outcome. A verified exact label fixes the value, an independently certified envelope restricts it, and an unverified label remains unrestricted rather than being set to zero. Combine each method's indicators by logical AND within each episode, preserving the joint baseline–candidate states, then take the attainable sums of their differences across equally weighted episodes. The fictional exercise allows any combination of admissible rowwise outcomes. A verified constraint involving more than one row would require a different joint calculation; the assumption about feasible values is not stochastic independence.

In the tornado audit, normalize the stated offset before joining products, match the storm and warning edition, and identify the spatial support of the impact reference. Nominal validity, issue time, confirmation time, surveyed impact and verified recipient receipt are distinct. In the tabletop, apply a common pre-dispatch feasibility check and evaluate on the same realized scenario after freezing each arm's decisions on its own stock. Maintain separate records for the review suggestion, final request, feasibility and any missing response.

### 3.31 Separate record identity, system state and instrument range

For the archival funding check, distinguish an initial action from the final net target. Match declaration, mission identifier and amendment, require agreement across reproduced copies, and keep the recorded approval, accounting date and evidence availability separate. Check the assigned agency's description against the keyed forms without promoting similar tasks into exact joins. For logistics, admit a delivery outcome only when a dispatch and the destination acknowledgment refer to the same trip, cargo and time window. If that acknowledgment is absent, receipt remains unknown. Do not infer it from an aggregate shipment count, a staging-area weight or a planned disposition.

For the fictional tabletop, bind packet position, stock and the submitted record to one transaction. Compare the restored cursor and ledger with the uninterrupted record at every split, test process exits before and after commit, and replay the same final without replacing it or counting its stock twice. Preserve separate states for missing, infeasible and dispatched decisions. This tests state recovery on the local filesystem without creating a study result.

For the fictional peak experiment, use a known measurement cap $c_i$, a physical curve $h_\theta(x_i)$, and observed value $z_i$. The compatible family is
$$
\mathcal H_{\mathrm{fit}} = \{h_\theta : \min(h_\theta(x_i),c_i)=z_i \;\text{for all training observations }i\}.
$$
A training-only wider-range probe is evaluated at low and high inputs against the same baseline readings. For a new input, report the range and midpoint of compatible peak values, flag an alert as unresolved if the range crosses the cutoff, and withhold the set-based prediction when no stipulated curve fits. Compare with a fixed rising curve and a direct fit that treats capped readings as exact. Evaluate the omitted physical law separately; the resulting population is a constructed set of cases, not a field sample.

For the Bellinge inlet study, audit the raw PLC-labelled water level, the cleaned levels and the two distinct rain products before constructing regressors. The [metadata audit](https://github.com/leonmarienga/ML-thesis/blob/f87946917a8248e95b2766f96fd9103d634c2b79/research/physical/bellinge_causal_source_gate/REPORT.md) found a cleaned 21:30 value interpolated from measured levels at 21:29 and 21:31. The [raw overlap audit](https://github.com/leonmarienga/ML-thesis/blob/828d9765552c11a634da4722076919374c62d40e/research/physical/bellinge_raw_overlap/REPORT.md) also found that historic KM2 documentation distributes a tip's rainfall back toward the preceding tip. A fixed one-minute shift cannot guarantee that the next tip was already observed; the exact archive transform and original receipt were not authenticated. Exclude the filled water levels and KM2 intensity from this forecasting comparison. For the separate [Årslev station archive](https://github.com/leonmarienga/ML-thesis/blob/48514bb10e21ffffb1ffdc3b0d4533301eecbcbc/research/physical/bellinge_aarslev_gate/REPORT.md), use measured totals over the previous ten minutes. UTC alignment matched 432 observations across three date probes in the provider's later archive, not 432 independent rain measurements or receipt records.

In the [Bellinge pilot protocol](https://github.com/leonmarienga/ML-thesis/blob/5fe93b2dec49e7a15721c36459bc80a87daeb0b9/research/physical/bellinge_aarslev_pilot/PROTOCOL.md), predict the recorded inlet-level change from the current minute to ten minutes later. Compare persistence with a fixed ridge regression using current level and two consecutive ten-minute level changes, then add the previous 30-minute rain total from Årslev, about 10 km east. The primary comparison assumes an additional ten-minute lag in rain availability; the zero- and twenty-minute variants are sensitivities, not verified delivery schedules. Require identical rows under all three assumptions, keep missing readings missing, and fit only on earlier seasons: train on 2016 for the 2017 test; train on 2016–2017 for the 2019 test. Report matched absolute error and a descriptive within-year calendar-block sensitivity, not independent event inference.

### 3.32 Controlled runoff transfer and recession

Three linked studies asked whether a compact physical surrogate could reproduce subcatchment runoff under unseen forcing and geometry. The [storm-shape fixture](https://github.com/leonmarienga/ML-thesis/blob/858cf6dedd3d5d45faf98b93b2b8fc8d2b8e0af5/research/synthetic/swmm_storm_shape/REPORT.md) used a pinned EPA SWMM 5.2.4 build and a fictional, fully impervious one-hectare catchment. Six one-hour storms delivered the same 24 mm with different within-hour profiles. Compare rainfall-depth and maximum-intensity proxies with simulated overland runoff peaks, and check the simulation summaries on two wet and routing step settings. The rainfall profiles were prescribed in full rather than forecast.

In the [memory transfer study](https://github.com/leonmarienga/ML-thesis/blob/20b3a56191269e6ea1c1a9020035ef8f6b5f9126/research/synthetic/swmm_memory_transfer/REPORT.md), fit the peak-intensity gain and choose the shared and geometry-scaled linear response timescales on 48 synthetic training cases only. Compare against the fixed mean- and maximum-intensity proxies. Evaluate 54 held cases at unseen depths; 18 also change storm shape, 24 also change geometry, and 12 change both. No complete rainfall forcing series appears in both partitions. Score the runoff peak in liters per second and inspect surface volume remaining at the four-hour cutoff separately from total water-balance closure.

The [nonlinear reduction](https://github.com/leonmarienga/ML-thesis/blob/12c188d1b62886560c1737517622732699825175/research/synthetic/swmm_nonlinear_recession/REPORT.md) freezes both linear controls and defines a single surface-depth state $h$ with $dh/dt=r-c h^{5/3}$, where $r$ is rainfall rate and $c=(W/A)\sqrt{s}/n$ for width $W$, area $A$, fractional slope $s$ and Manning roughness $n$ in SI units. Integrate wet steps using fourth-order Runge–Kutta and solve dry recession analytically. Compare peak runoff and remaining surface water against SWMM on 18 new combinations of three forcing shapes, two geometries and three depths. The nonlinear coefficient comes from the prescribed geometry; no parameter is fitted.

### 3.33 Compare like forecast windows and pair evidence about deliveries

Record the raw bulletin issue time, decoded-product issue time, interval of validity and authenticated user availability in separate fields. Admit a comparison to a fixed full-window score only when both validity endpoints match the intended observation support. An overlapping or shorter update can support a separately specified comparison, not a new prediction for hours that have already elapsed. Where a model grid and a gauge share horizontal coordinates, still verify the historic vertical reference, units and sign of the conversion before scoring heights.

For a receipt review, hold the dispatch plans and service horizon fixed. Calculate paired contrasts only over feasible shared route states, conditioning on evidence received by the cutoff when present. Apply the same latent state to both alternatives. Report the smallest and largest attained contrasts for total usable service and for the least-served zone; keep ties possible when the envelope includes zero. Candidate route access alone is not proof of arrival or usable receipt.

### 3.34 Separate storm forcing, antecedent state and field support

To isolate the role of prior wetting, hold the one-hectare geometry, 18 mm probe storm and its sampling window fixed in the [antecedent-state SWMM experiment](https://github.com/leonmarienga/ML-thesis/blob/35eec412c262a301daad7cb5778efda82f1c1ba1/research/synthetic/swmm_antecedent_state/REPORT.md). Cross dry and prewetted conditions with two Horton drying settings, and include an impervious control. Run the antecedent storm alone to check for persistent runoff during the same observation window. Compare one-minute subcatchment runoff peaks and window volumes on two numerical step settings; do not interpret either quantity as a gauge reading or a native solver peak.

For a field comparison, establish the gauge type, drainage geometry and valid measurement window independently of the runoff values. A rain gauge within one mapped unit does not necessarily represent the drainage area of a flume. Determine whether a polygon describes an incremental unit or the entire contributing area. Select storm windows from verified rainfall coverage before opening the held hydrographs, and compare past-only rainfall and measured soil moisture as distinct predictors. Verify the time coordinate, time zone, depth, quality flags and publication or delivery latency where the intended test requires those clocks.

For a peak comparison, record the sampling interval, phase, aggregation rule, datum and quality flag before matching times. Compare fine observations with the subset on the coarser time grid before attributing residual differences to the instruments or models; analyze block means separately from point samples. For a forward funding discovery frame, fix the declaration window without consulting amounts and group independently corroborated physical episodes across fiscal-year boundaries. A current registry copy does not establish which features were available at the initial decision.

### 3.35 Align the evidence with the intended decision

Each source is admitted to a defined analytical task rather than accepted for all uses. An administrative file is assessed for the event it records, the date of that event, the identity and scope of the instrument, and the completeness of its financial history. A dated posting action can establish a transaction event for one instrument. The declaration-level target also requires a complete positive and negative action chain, stable aggregation rules, and a common maturity date. Dates of approval, planned performance, archival publication, and public receipt are stored separately. None substitutes for a missing posting or availability date.

For measured discharge, an observation window is specified at the recording cadence. Aggregation across a 24-hour span is permitted for the comparison only when every expected sample is present; missing quarters are recorded rather than filled. Agreement with a daily aggregate illustrates compatibility with a candidate clock convention; it cannot recover the provider’s historical rule. For road-access evidence, the documented authority action, administrative project status, and reported use of an alternative are separate observations. A cutoff reconstruction admits an authority notice only if its effective and receipt times are both established and no later than the cutoff. Physical passability and vehicle capacity require additional evidence.

A constructed runoff experiment distinguishes observation error from structural model uncertainty. Two mass-conserving linear reservoirs are initialized with nonnegative volumes x and y. With release fractions a and d, synthetic flow in bin t is $q(t)=a(1-a)^t x+d(1-d)^t y$. The recorded early value differs from q(t) by a shared bounded bias and a bin-specific bounded residual. For a given pair (a,d), these constraints and an interval on $x+y$ define a bounded feasible polytope; the minimum and maximum of the sum over bins 3–6 give a model-conditional interval. The method retains intervals separately across rate pairs. Their envelope may bridge impossible values and is reported separately. A decision at a fixed synthetic threshold is conclusive only if every admitted value lies on the same side; infeasibility produces abstention. Two-reading and three-reading alternatives share a cutoff and target. Exact vertex enumeration was cross-checked with a separate linear-optimization solver [Profiled runoff uncertainty report and ledger](https://github.com/leonmarienga/ML-thesis/blob/7fad335bbbb73ba68a83d5c35aa6d15bcfb683b8/research/synthetic/runoff_profiled_bounds/REPORT.md).

### 3.36 Shared deadlines, common demand and portable training checks

A fixed case menu and a fixed staffing window define different evaluation questions. A fixed-menu comparison measures the quality of decisions on identical cases. A staffing-window comparison measures service delivered by a deadline to all assigned cases. For regime $r$, let $C_{rj}$ indicate whether a final decision on assigned case $j$ is recorded by the common cutoff, and let $S_{rj}$ be its service score when completed. The fictional timed fixture uses $U_r = \sum_{j:C_{rj}=1} S_{rj}$ and reports timely coverage $\sum_j C_{rj}/N$ separately. Omitting a case from the sum deliberately gives it zero service utility, not an imputed judgment-quality score. The controlled fixture holds case order, deadline and modeled advice-arrival scenario constant across regimes. A participant study would need approved random assignment, equal access to cases and scoring information, and an unaided second-look control to identify the contribution of advice rather than the contribution of having a second attempt.

An allocation pair is evaluated against the same exogenous demand vector whenever that demand is unaffected by either policy. The comparison reports the smallest and largest signed score differences across that common feasible set, not a subtraction of separately optimized score ranges. For flood extent, a relative elevation error shared across cells is treated differently from independent cell errors. A common change of coordinate reference applied equally to both water and ground elevations cancels and is not an uncertainty mechanism in this comparison.

Model reproducibility has separate levels: verification of archived outputs, installation and CLI launch, execution of a single original training fold on fictional inputs, and full historical retraining. A clean run of the third level verifies model execution and tests a particular channel of leakage by changing outer-held targets and classes while holding permitted inputs, splits and code fixed. It does not certify that historical features were available as of the decision cutoff.


### 3.37 Separating catastrophic screening, exact routing and amount estimation

The six-band model retains both USD 200–500 million and USD 500 million or more as separate categories. A review flag is a different output: it ranks records by probability of exceeding a threshold, then selects a fixed number for further attention. For threshold USD 200 million the score is the sum of the last two class probabilities; for USD 500 million it is the last class probability alone. Neither screen supplies the exact band or a dollar estimate. In each fiscal year the prespecified budget was the ceiling of 10% of the held cases; 2.5% and 5% cuts are explicitly post hoc workload sensitivities. Score ties use the case ID for deterministic selection.

The [training-only augmentation protocol](https://github.com/leonmarienga/ML-thesis/blob/bcad4b11ec057a232aba0a224a39e4c76a01ec4f/research/funding_rl/tail_state_season_swap/PROTOCOL.md) contrasts real-only training against matched repeats and synthetic changes to the state/month tuple. Each borrowed tuple comes from a earlier disaster episode different from the donor’s in the same hazard and declaration type. The donor class is kept only as a perturbation hypothesis, not an observed funding label for the new tuple. The points and calibration analysis are separate: the [upper-limit check](https://github.com/leonmarienga/ML-thesis/blob/140b7366b4c6a47c24e91ab9b44387db0c382202/research/funding_rl/upper_episode_calibration/PROTOCOL.md) holds archived metadata estimates fixed, calibrates on earlier years after excluding overlapping episode IDs, and contrasts declaration residuals with episode maxima. It compares raw dollar residuals and residuals scaled by the point estimate plus USD 1 million. The nominal 90% upper rank is ceil(0.9 × (n + 1)), where n is the number of calibration units. Where that rank exceeds the number of units it yields no finite upper limit. Accounting edition availability is not authenticated, so this is not an operational calibration.

### 3.38 Forward validation needs two distinct rare-event samples

A finite interval derived from an eligible calibration group does not establish coverage on new disasters. In the design calculation, a nominal 90% upper limit first becomes finite with nine exchangeable calibration units; it uses the largest calibration score. An actual-dollar subgroup is unknown at prediction time and cannot select its own interval. A separate evaluation would freeze the eligibility rule, endpoint and accounting edition, appoint a single index declaration per storm episode, and keep the evaluation episodes disjoint from fitting and calibration. The index rule must not use prediction outcomes. Shared storm groupings reduce leakage but do not establish independence or stability between years. [Exact planning calculation](https://github.com/leonmarienga/ML-thesis/blob/c746191f71e234fecd2491dad853cd2ccd44bc5a/research/funding_rl/tail_confirmation_design/REPORT.md).

### 3.39 A local-trend control for archived upstream transfer

At each emulated decision time in the archived 1992 Little Washita episode, impose a common zero-, one- or three-hour lag on the available Cement and East of Ninnekah observations. Use the latest eligible downstream sample as an anchor. Compare persistence and a recent local increment against transferring the upstream increment with unit, square-root drainage-area or full drainage-area scaling. The increment window equals the lead, and leads are measured from the emulated decision time, not the last measurement. No parameters were fitted. Only complete common slots enter contrasts; no archive gaps are filled. The imposed lags are not reconstructed receipt times. [Fixed comparison protocol](https://github.com/leonmarienga/ML-thesis/blob/63205dc140a04c63e11a7125c1b9f2c08abe70e0/research/physical/washita92_flow_increment/PROTOCOL.md).

### 3.40 Match the observation to the quantity being evaluated

In the [Andrew source audit](https://github.com/leonmarienga/ML-thesis/blob/0e0ff4cb0483061d2e8b5ec423bbf64c7e65feb3/research/funding_rl/andrew_1992_accounting/REPORT.md), use the storm as the independence unit and the declaration as the accounting unit. Require a signed record series with complete action dates, reversals and a common maturation cutoff. The [Little Washita archive guide](https://github.com/leonmarienga/ML-thesis/blob/94a682ce79ad8822b21d4dc66b09cf9584b84f6b/research/physical/washita_rain_products/NCAR_84005_SCHEMA_GATE.md) supplies a separate measurement example: record timestamps are fixed CST and the archived RAIN field refers to the preceding five-minute interval. The archive's UTC order filter does not imply UTC labels within the files. A native sample and dated station support are still needed before joining rainfall to discharge.

In the [peak-cadence experiment](https://github.com/leonmarienga/ML-thesis/blob/a5c55262dedc705d64365426eabb28e92661a748/research/synthetic/peak_clock_alias/REPORT.md), pass four equal-volume triangular pulses through instantaneous and interval-mean operators at three fixed cadences. Compare the operators with exact known peaks, and verify that every interval integral preserves mass. In the [district service certificate](https://github.com/leonmarienga/ML-thesis/blob/e8a25aa4de68d3736dfc5287e6853d5e2f60b517/research/synthetic/district_service_certificate/REPORT.md), enumerate receipts consistent with fixed community caps, district totals and available stock. For district total $r_G$ and feasible community cap $u_i$, the least compatible receipt at site $i$ is $\max(0,r_G-\sum_{j\in G,\,j\ne i}u_j)$. Label passage guaranteed only if every feasible within-district assignment meets the specified community floor; label it unresolved when both passing and failing assignments fit. These simulations concern different forms of aggregation and do not represent the same outcome.

### 3.41 Paired verification with incomplete outcomes

Compare two fixed probability forecasts on one prespecified episode roster. The paired Brier difference is the mean over episodes of the difference between their squared errors. Its contribution on an unresolved episode is affine in that episode's binary outcome. For a matched review workload, let the episode weight be its signed inclusion in the two queues; the weighted sum gives the difference in positive episodes captured. The same hypothetical completion is used for both forecasts or queues, and any admissible positive-count constraints are applied jointly. Divide hit difference by the common workload for precision or the common completed-positive count for recall; do not subtract separate extrema generated by incompatible assignments. These are bounds on a fixed roster, not confidence intervals. [Probability audit](https://github.com/leonmarienga/ML-thesis/blob/4bdeede36db2dbf35e8e03428f15cb781be78711/research/synthetic/brier_partial_labels/REPORT.md); [workload audit](https://github.com/leonmarienga/ML-thesis/blob/321dbc1577c457f9666ee6f13f3f77659e72b467/research/synthetic/paired_review_budget/REPORT.md).

### 3.42 Match review units, data availability and verification support

For retrospective review, rank declarations within fiscal year by the sum of the three upper-band probabilities. Allocate the top ceiling of 10% of declarations each year, breaking ties by declaration number. Freeze those declaration alerts before collapsing them to previously archived episode groups. An episode counts as positive if at least one member meets the $50 million archived obligation threshold; do not sum awards across declarations. Report two different coverage definitions: direct coverage requires alerting on a positive member, while broad coverage credits an alert on any member. Neither is an estimate of real-time review unless linked cases were identifiable at the time. [Timing and episode audit](https://github.com/leonmarienga/ML-thesis/blob/733971ac1787e976fd90a49ba5453c868a06e790/research/funding_rl/timing_episode_review/REPORT.md).

For data admission, record measurement, preparation, first-public availability and recipient receipt separately. Match financial records by declaration identity, unit and accounting maturity before comparing amounts. For streamflow transfer, compare only on the prespecified common timestamp panel; if its coverage gate fails, report archive coverage without calculating skill. [California fire accounting audit](https://github.com/leonmarienga/ML-thesis/blob/e8e918d6b23fa075d5f83e864f56d3e974626cfc/research/funding_rl/california_fire_identity/REPORT.md); [Puerto Rico communications and delivery audit](https://github.com/leonmarienga/ML-thesis/blob/472f553fc2dae15dc4f5bb6304f6969d46443c12/research/authentic/puerto_rico_comm_dpm/REPORT.md); [Big Dry Creek coverage gate](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md).

### 3.43 Cross-watershed transfer and assignment-time evidence

For the Llano diagnostic, the 2018 Mason and Llano gauges define one upstream–downstream pair. Let $a=t-d$ denote the most recent observation permitted by an imposed delay $d$, and $h$ the forecast lead. Persistence uses downstream discharge at $a$; local trend adds its change from $a-h$ to $a$. The upstream alternatives instead add the upstream discharge change over that interval, scaled by 1, the square root of $4197/3247$, or $4197/3247$. Predictions are floored at zero and verified against downstream discharge at $t+h$. The archive is restricted to approved, unqualified observations on the exact quarter-hour grid. A shared panel across leads of 1, 3 and 6 hours and delays of 0, 1 and 3 hours must retain at least 346/384 slots overall, 72 per local day and no gap longer than six hours. The primary comparison is square-root transfer against both controls at a three-hour lead and one-hour delay; no lag or area parameter is fitted. [Llano locked replay](https://github.com/leonmarienga/ML-thesis/blob/315ba2094d95ba0441c4f76d502a467526b17b4a/research/physical/llano18_transfer_gate/RESULTS.md).

An assignment-level initial-obligation model and a later band-transition model address different questions. The first admits only fields available before the first signed action, not final duration, later physical work, or revised funding. The second conditions on the known initial amount and a prespecified accounting maturity, retains up, unchanged and down outcomes, and compares against no move, a training-only transition table and the latest eligible balance at a later landmark. Use threshold distance and whole-episode chronological separation. Retain distinct fields for whole-scope estimate, installment, signed action, cumulative obligation, actual work, replacement linkage and documented reason. Do not transfer declaration-level six-band labels to assignment-level bins. [Maui form audit](https://github.com/leonmarienga/ML-thesis/blob/4a1777f66780d9f80e560de5b52f989bda1cb450/research/funding_rl/mission_installment_admission/REPORT.md); [Fictional transition enumeration](https://github.com/leonmarienga/ML-thesis/blob/1637dbf76ce57bf4a39c78f0589dd185c58dec69/research/synthetic/mission_initial_band_noise/REPORT.md).

### 3.44 Comparable evidence in model review and human–AI evaluation

The model review interface compares results only within the scope specified by the evidence ledger: outcome definition, cohort, information cutoff and, when applicable, screening effort. Declaration-time and 72-hour panels describe staged evidence on matched historical declarations; they do not imply authenticated delivery of each feature at the stated time. The equal-effort screen and classifier output are separate because their alert counts differ. The 80% recall line is a design goal, not a decision threshold, an interval bound or evidence that a rare band meets the target. A missing or undefined metric is displayed as unavailable, not zero. User-supplied aggregate CSV is previewed without joining or ranking it against verified results. [Scope and reproduction record](https://github.com/leonmarienga/ML-thesis/blob/51bc3fae1b989899881876c25df6e989a51d1d48/research/software/comparison_viewer/REPORT.md).

For RQ5, the fictional case-register rehearsal tests whether the two scripted arms receive the same case sequences without changing arms. Declared scenario families may not cross calibration and rehearsal partitions. With four cases, four order sequences balance both position and immediate predecessor within each arm. A case-keyed AI-only benchmark is valid here only for a controller with reset state at every case. A shared inventory experiment instead requires a benchmark for each predeclared ordered trajectory and initial state; neither benchmark obtains extra independent observations by copying its scores to participant slots. This fixture registers IDs and declared lineages, not decision content or an executable treatment. [Case-register protocol and tests](https://github.com/leonmarienga/ML-thesis/blob/d0255af1467d227e5abdb172bd71e01d74e46355/research/followup_20261128/rq5_case_bank_register/REPORT.md).

### 3.45 Fixed case scoring and bounded physical and funding evidence

The physical archive gate requires a matched observation definition, location, applicable processing epoch and eligible timestamps before scoring. For a separate fictional test, use a nonnegative upstream pulse, a three-term causal smoothing filter and an independently timed tributary pulse. Compare fixed upstream-increment transfer against downstream persistence and own-increment trend on the same issue windows. Even the favorable gain-matched setting represents a sensitivity experiment, not calibrated hydraulics. For assignment-time funding features, distinguish regional activation, a scoped signed request, mobilization, design and contract milestones, and delivery. For the RQ5 rehearsal, reset stock on every case; compare integer allocations under common demands and route caps. The deterministic comparator prioritizes sorted coverage fractions, then weighted delivery. A blocked positive-demand zone remains in the denominator. [Physical experiment](https://github.com/leonmarienga/ML-thesis/blob/defed0cd1661fcbd5e4c913adaaf4a848a5ebf51/research/synthetic/tributary_transfer_stress/REPORT.md); [assignment trace](https://github.com/leonmarienga/ML-thesis/blob/8d60d42399f453c914c3d3093ffa0213f3600b86/research/authentic/dfa95_request_linkage/MAUI_SCOPE_CLOCKS.md); [comparator contract](https://github.com/leonmarienga/ML-thesis/blob/b50288eec6bc9320b5063994db79da6980f37205/research/followup_20261128/rq5_reset_comparator/REPORT.md).

### 3.46 Verify independence and comparator identity

For post-fire observations, the two deposit rosters were joined on normalized fire name, state and ignition year before any outcomes were read. This catalog join screens for overlap, but does not establish a full calibration roster, shared storms, monitored negatives, feature receipt or identical observations. The admissible holdout unit must account for both repeated outlets within a fire and meteorological dependence across fires.

A separate fictional cost experiment tested a training mean, three sector means and shrinkage towards the training mean with eight fixed pseudo-observations per sector. Each of 100 predetermined seeds generated 12 training and 12 held episodes. The same draws were used under homogeneous, stable-sector and reversed-sector regimes; only the held effects changed between the latter two. The evaluation target was a quantity-weighted total of fictional resource costs. It was not an estimate of contractor bids, government cost estimates or FEMA obligations.

For the scripted allocation rehearsal, 12 plans from four fixed single-commodity cases were assessed twice through the same scoring logic, using a module import and a CLI call. Arrival quantities equalled dispatched quantities. The exhaustive cross-check enumerated 196 feasible plans across cases. A common score and a policy are distinct: minimum zone coverage then total service is not the same policy as maximizing the entire sorted vector of zone coverages. The old zone weights were not substituted into the scorer's commodity weights.

### 3.47 Match comparisons across source, effort and label resolution

Physical evidence was screened on source lineage before any new scoring. A catalog footprint derived from the forecast input is not an independent observation. A new atmospheric archive must cover the same monitored storm, location and period; a modern hydrologic comparison needs the correct gauge epoch and regulated discharge scope. Historical publication dates and final record timestamps are different from decision-time receipt.

Three controlled comparisons varied the evaluation unit without changing the underlying decision evidence. The screening study compared fixed numbers of alerts and fixed minutes. It calculated expected detections from fictional marginal probabilities; the queue used only the nominal probabilities. The allocation study selected a fixed first shipment, with a minimum early shipment per zone if required, and permitted a second decision only after route availability was revealed. The band refinement study scored the joint probability of each observed child as the product of the probability of its parent and the conditional probability of that child. The within-parent score uses the true parent as a diagnostic; the full model cannot assume it knows that parent.

### 3.48 Separate fitting-time availability, prediction-time inputs and evaluation targets

A forward split separates calendar periods and known event groups, but neither establishes the financial edition available for fitting. A usable vintage-aware design records the training origin, edition identifier, effective action date, certification of when that edition was available, and assessment horizon. An unknown availability date keeps the observation out of a time-valid fit until resolved. Event end does not substitute for funding maturity. Changing the target from a later cumulative obligation to an earlier obligation also changes the research question and must be explicitly evaluated as a different estimand.

Tests for held-out outcome independence should begin before any join, eligible-row selection or cached feature materialization that could depend on later records. Keep legitimate evidence and the fitting roster fixed in that test, perturb later inputs and held targets separately, rebuild in clean caches and compare the complete prediction trace. Change an admissible input in a positive control. These checks augment, rather than replace, verification of the original source edition and its release clock.

### 3.49 Evidence editions, rare-case screening and in-horizon service

Separate the observation interval, nominal archive key, bulletin heading and recipient receipt. For the Hurricane Ian point audit, hold the 24 observation hour ends and 24 nominal bulletin files fixed; match the station and observation end, and retain each matching row, missing marker and heading. Compare the earliest numeric edition within the sample and the current annual series only on matched hours, then report unmatched coverage separately. Neither the filename nor an archive heading proves the first delivery of a bulletin.

For candidate exclusions, treat the complete ordered search as part of training. In a transparent sensitivity calculation with retention probability \(p\), \(n\) independent positive episodes and \(m\) independent rule blocks, the probability of finding at least one sample-perfect rule is \(1-(1-p^n)^m\). Rules within a block are duplicates by construction. This calculation is not a substitute for measuring recall, precision and review workload on a fresh episode-separated cohort.

For allocation, freeze the request edition known at the decision cutoff, reject conflicting payloads with equal revision and separate departures from useful in-horizon delivery. A handoff caps delivery at the minimum of dispatched stock and usable handling-plus-transport capacity; material at the transfer site does not count as destination receipt. Evaluate the nominal and stress-aware policies on both the same normal and the same disrupted scenarios.

### 3.50 Source reconciliation and stress-test comparators

Archive admission uses separate identity, accounting and time checks. Join disaster and mission records on a verified declaration, organization and action chain, with cancellation, replacement and later reopening represented explicitly. Preserve the quoted financial concept, especially the difference between an audit cost line, a bill, a contract award and signed net obligations. An internally consistent partial sum is not a mature outcome. Where two fields both appear to indicate issue time, retain both and replay the same cutoff under each documented clock without assuming either is receipt.

For calibration sensitivity, keep the constructed low-support and better-support pairs separate from held input depths, then compare an unconstrained two-point line, a fixed source curve, a fitted threshold curve and a source-penalized fit to the same threshold curve. A second generator changes response only above the calibration range. For review-capacity sensitivity, compare uncertainty rankings against minimizing expected error cost, with the automatic-only rule as a comparator, a common review limit and no requirement to fill every slot. Conditional reviewer errors are assigned in the simulation and are not participant estimates.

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

#### Historical forest: exact routing by band

The 80-tree workbook forest matched 308 of 376 historical funding bands (81.91%; macro F1 39.93%; mean absolute dollar error $18.30M). Its own metadata-only control matched 272 and the always-lowest-class control matched 266. This is a different experiment from the [matched timing ablation](https://github.com/leonmarienga/ML-thesis/blob/238d03a7655b1e8dd7d6b8e41a8d2ab1d245a751/research/funding_rl/track_a_claim_validity/REPORT.md), where the 72-hour mission proxy matched 241 of 376 and was not validated against records known to have been visible at the cutoff. The frozen 830/912 result remains the historical outcome-conditioned reconstruction.

**Table T42.** Exact historical band matches for the workbook forest. These are row-wise recalls, not deployable accuracy estimates.

| Eventual obligation band | Held declarations | Exact matches | Recall |
| --- | ---: | ---: | ---: |
| Under $100K | 266 | 245 | 92.11% |
| $100K to under $1M | 50 | 33 | 66.00% |
| $1M to under $50M | 47 | 28 | 59.57% |
| $50M to under $200M | 9 | 2 | 22.22% |
| $200M to under $500M | 1 | 0 | 0.00% |
| $500M and above | 3 | 0 | 0.00% |
| Overall | 376 | 308 | 81.91% |

Only two of 13 cases of at least $50M landed in their exact band. Six were flagged as $50M or above at the same model's eight alerts, including the two exactly routed cases. The separate received-date study matched 80 of 135 at its day-30 proxy, using a different target and cohort; the difference between those percentages cannot measure the effect of leakage.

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

In the [reporting and route-access experiment](https://github.com/leonmarienga/ML-thesis/blob/c017a92eae2664b2823a9838c2a9bbb1e040579c/research/synthetic/joint_report_access_policy/REPORT.md), the nominal, maximin and minimax-regret rules all uniquely select two crates for the uncertain zone in every observable state at the primary volume weight of one-half. Its worst overall expected utility is 43/20 and its worst regret is 7/120. Protecting the no-request group with a one-crate shipment in that state raises its conditional lower bound by 7/60, but lowers the overall bound by 2/15 and raises worst regret to 23/120. The nominal rule remains an optimizer of both overall robustness criteria at the two prespecified sensitivity weights. The 4,125 checked scores describe fictional laws, not deliveries to field recipients.

### 4.11 Conditional response gains and the gap between activation and delivery

At Sheepmount, the two observed-rain models lowered Desmond whole-trajectory error by 19.3% and 15.2% relative to dry recession, but missed the 5 December within-day peak magnitude by 1.284 and 1.405 mm/h. In the separate fictional study, constrained fits helped the saturating mechanism but lost in both two-store scenarios in all ten repetitions. The Salima operations report documents a separate implementation constraint: the selected district had a reported trigger, but no planned household cash transfers were completed. Appendix M traces these results.

### 4.12 Controlled hydraulic dynamics and archive admission

The reduced and full solvers retained water in the isolated pond in the benchmark, but the reduced series reached the common wet criterion 3 and 8 saved minutes later at the two probes. The published display cells did not match the native probe cells; the comparison used the latter. The Carlisle footprint and warnings describe different parts of Desmond without creating independent test cases. The locked Beryl rainfall/discharge candidate was not scored because the Stage IV completeness check failed (Appendix N).

### 4.13 Evidence revised after the physical verification edition

At the four Ridgecrest probes, archived intensity differences between early and later editions fell between −0.90 and +0.02, with the latter near source display resolution. The archive does not establish accuracy against observations or when each map reached responders. In the rare-event fixture, fixed source borrowing improved expected Brier loss in three of six prespecified settings; bounded borrowing improved five of six but still harmed the 0.5% rate with 60 fictional training episodes. In the route experiment the two selection rules agreed in three of four settings. For the 72%/72% setting, retaining the independent plan and varying only the routes' joint opening probability moved expected least-zone coverage between 22% and 36%, while expected total coverage stayed at 36%.

### 4.14 When archive matching and marginal risks are insufficient

The May 2020 Midland statement supplies an issue-dated stage crest forecast, but the linked NOAA and USGS catalogs give incompatible peak values and do not establish the historical vertical reference. The forecast was not scored. In a separate fictional dynamic-rating exercise, a past-only derivative improved on the static proxy in six of eight conditions with a true derivative effect. The future-using centered derivative improved in all eight. Neither improved any of eight conditions without that effect. The results test clock and noise assumptions rather than validate a real rating curve.

Changing the objective from finding positive declarations to finding distinct positive episodes changed the best fictional review set even under identical marginal risks. In a different simulation, raising expected least-zone service by prepositioning some kits at a shared hub lowered the modeled service floor under hub closure. A planned study sensitivity also found that a single missing fictional hybrid score could leave the sign of the full-ledger difference unresolved. Table P1 and Appendix P give the denominators, comparison rules and limits.

### 4.15 Follow-up evidence and decision stress tests

The forward funding screen found one independent winter-storm episode. Separate announcement material supported documentary cutoff rules but did not authenticate receipt at those cutoffs. The tsunami audit found materially different NOAA measurements at matched minutes and excluded time-shifted model displays from arrival scoring. In the hypothetical verification studies, a dependence error reversed a staged-screening gain, a complete audit of alerts did not identify recall, and partial demand verification did not improve on immediate dispatch. Table Q1 reports each comparison in its own unit. None changes the funding or operational evaluation.

### 4.16 Where candidate evidence did not transfer

The provisional April–June declaration roster contained related records and a composite storm window; none became an admitted monetary test case. Two authentic archived Guam forecasts likewise yielded no comparable score. In deliberately matched synthetic runoff, the physical offset helped when training was scarce; the same design lost under changed infiltration or routing. The tabletop replay distinguished feasible zero service, infeasible plans and absent outcomes while holding the scorer fixed. Table R1 reports the separate units and acceptance limits.

### 4.17 Results with incomplete verification or unchanged marginal forecasts

Appendix S gives explicit no-score and sensitivity results. The Ahero warning footprint includes the bridge sampling point, but the later published Muhoroni chart and ambiguous gauge identifiers do not establish a bridge hydrograph or lead time. The independent-store diagnostic shows that outlet agreement does not identify storage order. In the constructed examples, the monetary complete-case comparison can reverse on its full roster; reserve placement changes despite identical marginal forecasts; and the exact test cannot always reject even when every compatible descriptive mean favors the hybrid arm. These are not new independent funding, physical forecast, field delivery or participant effects.

### 4.18 Survey editions, anomalous swath cores and minimum delivery

Four archived tornado survey statements pass a document issue-time check. By 17 December 2021 at 00 UTC, statements describe the Newbern and Craighead paths even though corresponding line IDs are absent from that database snapshot. The Paducah 128-mile extent is specifically not the complete 165.6503-mile database extent at that cutoff. None establishes availability to a particular decision-maker. Two older disaster searches found exact documentary locators, but neither produced an independently comparable signed FEMA Mission Assignment target. Appendix T records these admission results.

In the fictional hidden-core, edge-anchor case with eight nominal training profiles per seed, the hybrid reduces median missing-cell error across seeds relative to direct fitting (1.008 to 0.612), while peak error rises (1.167 to 2.753). At 80% and 70% route success, the fictional balanced split raises the chance of both zones receiving at least one crate from 50–70% to 80–100%, but all plans remain at 50–70% for two crates per zone. The verified offline explorer reports both kinds of service and retains the uncertainty range.

### 4.19 Paired transport notices, conditional detour value and validation gates

The Helene audit identified two Tennessee notices co-reporting the I-40 state-line closure and the I-26 closure near Unicoi mile 40. An October construction bulletin directs through traffic via I-81 and I-77 while also noting possible I-81 lane restrictions. The November I-26 update narrowed the stated width limit from 12 to 10 feet and excluded overweight vehicles. These are scoped, retrospectively indexed official notices, not end-to-end journeys or proof of first receipt. At Ahero, five of six radar records for the fixed week supplied no usable data within the 1.25 km bridge buffer; the sixth covered part of the buffer and detected nearby flooding, but the bridge sample was excluded. Neither case supports a vehicle-level passability series.

In the fictional shared-bridge example, the original plan has 10.90% probability of serving neither zone, 72.90% probability of serving both and 1.62 zones served in expectation. The separate detour retains 75% marginal reliability in every dependence scenario. If it is independent of bridge state, those three metrics become 4.75%, 60.75% and 1.56; when it is least reliable during closure, they are 11.50%, 67.50% and 1.56. Thus expected coverage is unchanged across the detour scenarios while complete failure reverses against the shared plan. All 216 exact synthetic rows were independently checked; they provide no observed frequency.

Four cyclone declarations belonged to three episodes and furnished no comparable signed obligation label. The same-episode Andrew declarations exercise the overlap check under hypothetical split roles; they do not expand a held funding population. The fictional tabletop request rehearsal exposed advice only during hybrid review, recorded equal scores for matched feasible plans, and accepted one of 16 same-process concurrent final attempts. The rehearsal did not test actual authentication, distributed storage, independent AI advice quality or human effects. Appendix U lists the source and test boundaries.

### 4.20 Timing, stock carryover and historical funding checks

Across 96 synthetic forcing configurations, changing only travel time leaves the full-period peak unchanged but switches the six-hour threshold indicator in 73 cases. All twelve-hour indicators are unchanged. The nominal mixture and its single-lag control make the same alert choices in the declared cost grid. At cost 0.4 the bounded policy reduces the highest loss across the tested distributions from 0.37361 to 0.30417, while increasing nominal loss from 0.24340 to 0.30417 and the alert fraction from 50% to about 76%. These are modeled loss units, not provider warning performance.

The authentic Saint Helena pilot has 20 complete paired threshold-window checks across five overlapping issues from one previously examined storm. Neither forecast nor observation contains a sampled event at the two reference thresholds. Separately, the January 2023 approved stage series brackets a sampled 16-foot transition from 15.93 ft at 15:45 UTC to 16.28 ft at 16:00 UTC. This selected witness has no paired forecast. The new evidence does not estimate sensitivity, crossing-time error or operational lead time.

The [selected March 2021 Nashville case](https://github.com/leonmarienga/ML-thesis/blob/51e3ba75d49540938ccd4f73e07efc9071549b6b/research/streamflow_vintage/nashville_202103/REPORT.md) bracketed a sampled 40-ft crossing between 00:00 and 00:30 UTC on 29 March. Its initial bulletin's authored timestamp predates that bracket by 15 h 35 min to 16 h 05 min; original receipt is unknown. In the [fixed 2022 quarter at the same gauge](https://github.com/leonmarienga/ML-thesis/blob/4802d8992eca489495ee5185fbfb8ab386551937/research/streamflow_vintage/nashville_fixed_cohort/stage_result/REPORT.md), none of the 4,298 approved samples reached 40 ft. The sampled peak was 34.60 ft; 22 of 4,320 slots were missing. The archive contained ten editions of one flood advisory and no matching flood warning. All ten quoted stage observations matched the archive to the printed tenth of a foot at the stated sample time, and nine editions explicitly stated the 40-ft level. The structured onset, crest and end time fields were blank; prose projections were not scored.

The [Stawamus audit](https://github.com/leonmarienga/ML-thesis/blob/009450bd2808aab83c7c7bbcb3ae2daf5d02ca7c/research/streamflow_vintage/stawamus_clock/REPORT.md) corroborated the UTC−07:00 civil offset for the bulletin's 08:30 heading on 11 November 2026. The reported current discharge of 88.6 m³/s matched none of the 13 provisional samples in the fixed 15:00–16:00 UTC window (68.0–81.9 m³/s). Neither the original sample timestamp nor the feed version is known.

The AI-only comparator and its stock updates replay exactly over 36 constructed scenarios; the upper bound that knows the second packet improves summed minimum service in ten. First actions are invariant across the three possible futures for each of twelve fixed current contexts. In the causal reservation follow-up, at half weight on immediate minimum coverage the nominal reserve improves open-heavy mean utility by 5/18 relative to myopic but loses 5/144 under a closure-heavy shift. Protected and robust policies keep first minimum coverage in all twelve contexts at all three declared weights, yet lower first useful delivery in five contexts at each weight.

The funding audit locates the Inspector General report H-16-95 and cites pages 69 and 71 from the later House report. The Houston and Georgia figures are estimated state shares; the audit summary does not assign either value to an authenticated federal ledger row. Two distinct 1994 Georgia flood declarations defeat a name-only link. No signed comparable funding outcome is added.

The [Cedar Rapids control](https://github.com/leonmarienga/ML-thesis/blob/4cd7a243b0cf03c88c506837cb07fd752883f376/research/streamflow_vintage/cedar_rapids_locked_cohort/stage_result/REPORT.md) retains 4,308 of 4,320 half-hour positions and another 4,307 intervening quarter-hour samples. The maximum sampled height changes from 5.38 to 5.39 ft, with no sampled value reaching the fixed analytic 12.0-ft level. No member was returned by the 28 archived product queries. These observations do not establish continuous non-exceedance, message absence or the 2022 operational threshold and datum.

In the [selected Skagit control](https://github.com/leonmarienga/ML-thesis/blob/04293d07a3d672446cb014a545cbbe2a2faeddfc/research/streamflow_vintage/skagit_selected_positive/stage_result/REPORT.md), 255 of 288 half-hour positions and 521 native observations were admitted. Native observations tighten two sampled rises through 28.0 ft to 12:45–13:00 UTC on 13 November and 02:15–02:30 UTC on 15 November. The unqualified sampled maximum is 36.87 ft rather than the half-hour maximum of 36.80 ft; gaps of four hours and nine hours two minutes prevent confirming the crest. The [fully recovered warning roster](https://github.com/leonmarienga/ML-thesis/blob/328e85330dd20b8a656c29e3e327759bdd0f678f/research/streamflow_vintage/skagit_selected_positive/warning_recovery/REPORT.md) contains 27 gauge segments under two warning keys, not 27 independent events.

The [Skagit provenance comparison](https://github.com/leonmarienga/ML-thesis/blob/64c6af758e70109ddaba39f76fd7830babac6d04/research/streamflow_vintage/skagit_selected_positive/crest_provenance/REPORT.md) matches the USGS annual stage of 36.99 ft to the equipment-qualified continuous row excluded from that calculation. The station's 3.80-ft offset reproduces the survey's USGS-attributed water-surface elevation of 40.79 ft NAVD88. Two nearby post-event marks are 0.16 ft lower and 0.03 ft higher than that elevation; they are not readings at a known clock time. NOAA's separate provisional 37.32-ft listing is unresolved. The arithmetic does not replace an excluded observation, reconstruct the crest, certify the local reference at both crossings or establish warning receipt.

### 4.21 Reference sensitivity, dated ledgers and reproducible review

The Ahero panel admitted the eight exact fields over the complete fixed footprint (Table T23). Both archived cycles were below both final references on March 22. Moving to the later archived cycle reduced the absolute two-day difference to SAT from 23.10 to 14.93 mm, but increased it against RNL from 2.47 to 5.70 mm. The later field was below SAT and above RNL. The final reference surfaces share their five-day total by construction (Climate Hazards Center, n.d.); the result is a one-episode dependence on reference choice, not a measured forecast improvement.

**Table T23.** Area-weighted archived and reference rainfall on the Ahero bridge-proxy catchment, by date label (mm). Totals were computed before rounding. The forecast dates are nominal cycles, not verified public release times.

| Field | 21 March 2026 | 22 March 2026 | Two-day total |
| --- | ---: | ---: | ---: |
| CHIRPS3-GEFS, nominal 18 March | 25.64 | 19.00 | 44.64 |
| CHIRPS3-GEFS, nominal 19 March | 30.09 | 22.72 | 52.81 |
| Final CHIRPS3 SAT | 29.29 | 38.45 | 67.74 |
| Final CHIRPS3 RNL | 22.81 | 24.30 | 47.11 |

The provider dates the default Early Estimates transition to October 2025, distinct from the July 2026 retirement of legacy CHIRPS2-GEFS production (Climate Hazards Center, n.d.). An April report used CHIRPS3-GEFS for a different regional anomaly window (GEOGLAM, 2026, Figure 1). That documents use before July, not release of any of the four Ahero forecasts. Their surviving copies have later archive modifications; no original object-level availability was authenticated.

The [Katrina accounting screen](https://github.com/leonmarienga/ML-thesis/blob/53cbdd4303094c54159c6e14a9194317bea78b2a/research/funding_rl/gao_2005_vintages/REPORT.md) verified 23 published quantities but admitted no signed declaration-level outcome. Rounded FEMA assignment totals for the Department of Defense fell in the reported vintages while those for the Army Corps of Engineers rose. On 5 April 2006, $481 million denoted one measure of obligations incurred by the Department of Defense and a different, broader reimbursement measure in the same audit (U.S. Government Accountability Office, 2006, pp. 13–16). A missing performer record or zero approved reimbursement was not a signed obligation zero. The fixed 20× candidate was not rescored or promoted.

In each storage race, eight worker attempts left at most one final decision and one final receipt. An interruption before commit left neither; an interruption after commit preserved both. The request-layer replay checked 39 public responses, including exact retries, refused conflicts, and advice limited to eligible hybrid review. The [Chromium reviewer replay](https://github.com/leonmarienga/ML-thesis/blob/09b969194d82306243869f6a7e5c22ce0a7a3a87/research/followup_20261128/rq5_storage_viewer/REPORT.md) used independent contexts at two viewport widths. A deliberately failed request cleared the displayed advice. Retrying after reload preserved one final receipt per viewport. Direct database readback distinguished a scored infeasible submission (zero) from an unsubmitted timeout (no score).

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

### 4.23 Additional tests of evidence admissibility and decision assurance

**Table T25.** Follow-up evidence checks and their interpretation limits

| Evidence | Verified result | Interpretation limit |
|---|---|---|
| [Harvey preliminary reports](https://github.com/leonmarienga/ML-thesis/blob/049f596c9b20b31f5b1b31b5338e3338c564946d/research/physical/harvey_lsr_clock/REPORT.md) | Eleven displayed rows reduced to nine keys; eight have earlier event times than the first tested cutoff, but the exact summary was not yet issued and no receipt was verified. | Does not exclude earlier versions; reported accumulation periods differ. |
| [Harvey survey coverage](https://github.com/leonmarienga/ML-thesis/blob/d1c542ac56812f387a20eb21459b4544dfd35c63/research/physical/harvey_hwm_footprint/REPORT.md) | Nine groups contain 452 tabulated marks over 1,297 mapped reach miles. | A compiled maximum footprint is not a simultaneous water surface; marks used in a map cannot independently validate that map. |
| [Maria cost revisions](https://github.com/leonmarienga/ML-thesis/blob/5c0106edaa1c5b46b324fd4fc9715b2a5f68329e/research/funding_rl/maria_uscg_vintage/REPORT.md) and [2017 workforce closeouts](https://github.com/leonmarienga/ML-thesis/blob/ee918f6dd5106d6ca4def97308dad70af53e9dee/research/funding_rl/scf_closeout/REPORT.md) | The Maria estimate moved from $20M to $35M across seven dated documentary entries. The workforce audit's approximately $14M still open and the later 85% closeout count use different clocks, quantities and described scopes. | No signed declaration-wide target or reliable decision-time receipt was recovered. |
| [Fictional runoff bounds](https://github.com/leonmarienga/ML-thesis/blob/feaef084e416d1a8e99da15304bfbc3afc00723a/research/synthetic/runoff_identified_bounds/REPORT.md) | Nominal widths averaged 15.340, 8.276 and 6.264 for forcing only, one and two readings, with 36/36 covered each. Under drift and rate shift, two-reading coverage was 0/30 and 0/9 even among nonempty intervals. | A narrower, feasible model interval can still be wrong. The forcing range was centered on the generated truth and cases are matched fictional configurations. |
| [Fictional rare-event assurance](https://github.com/leonmarienga/ML-thesis/blob/9185ccdb1426bb3042492d3cb74ed42b5ce9ee54/research/synthetic/episode_coverage_assurance/REPORT.md) | For one prespecified coverage floor of 90%, one-sided alpha 0.05 and assumed true coverage of 95%, power first reaches 80% at 179 episodes but some larger counts below 203 still fall short. | This is design sensitivity for a discrete test, not calibration evidence or a cohort quota. |
| [Fictional inventory recourse](https://github.com/leonmarienga/ML-thesis/blob/6552471b22a5649384e0bce178ba67c11bec399e/research/synthetic/cold_chain_recourse/REPORT.md) | Modeled expected shortage fell from three to two units with perfect usable stock information before late commitment; a demand-only signal left it unchanged. | Depends on the assumed information quality and scenario; no clinical or field implication. |
| [Fictional advice diagnostic](https://github.com/leonmarienga/ML-thesis/blob/109715fb4e4e4905472b1546d405ed131df0088c/research/followup_20261128/rq5_advice_quality/REPORT.md) | Each script adopted two offers across five visits (two of four with a different offer); mean total coverage changed by +3.4 and −4.0 percentage points. | Adoption alone is not helpfulness; no participants were enrolled or scored. |
| [Offline export viewer](https://github.com/leonmarienga/ML-thesis/blob/2662c40d854f3e9dfbf4646459e9833978c3719e/research/prototype/bound_export/REPORT.md) | Five fictional cards, ten keyboard interactions at two widths and three rejected registry mutations. | A matching digest checks bytes, not source truth, completeness or operational authority. |

### 4.24 Real record vintages and fictional decision robustness

Table T26 separates two documentary findings from two fictional replays. The authentic audits do not add labels to the funding benchmark or an independent physical performance cohort. The two synthetic experiments answer different questions and their counts are not pooled.

Table: Post-release evidence on clocks, censored peaks and lot routing (T26)

| Research question and evidence | Verified result | Qualification |
|---|---|---|
| RQ1, [Sandy mission assignment chronology](https://github.com/leonmarienga/ML-thesis/blob/5bcf5ebb95de5213dddd8b7dc6e5554fbc181d96/research/funding_rl/sandy_dla_vintage/REPORT.md) | The revised DLA instrument was issued as a retroactive replacement; using its performance start as the action date falsely admits it at 21 calendar cutoffs. | Two linked IDs, different scopes and cost shares; no complete signed declaration ledger. |
| RQ2, [Whitesburg gauge loss](https://github.com/leonmarienga/ML-thesis/blob/319782932de1896bdcf194bf1be1e72dc1702424/research/streamflow_vintage/whitesburg_gauge_failure/REPORT.md) | At three illustrative cutoffs, 2/3/5 records pass a filter on any cited dated clock, 0/1/2 pass the alert timestamp filter, and 0/0/0 have verified recipient clocks. | Near-21-ft pre-failure narrative and later 22.0-ft rounded value are not proven to describe the same data vintage. Two impact-onset times reuse gauge crossings. |
| RQ2, [paired peak loss with incomplete observations](https://github.com/leonmarienga/ML-thesis/blob/7f971d91059d836c22baa7c681f96755c48cd03d/research/synthetic/paired_censored_peaks/REPORT.md) | In 4 of 12 fictional severity-linked cases, complete-case evaluation reversed the model ranking. With valid late lower readings, paired bounds resolve 4 of 12 instead of 0 of 12. | Identification for the constructed finite set, not coverage or validation on real episodes. |
| RQ4, [shelf-life routing](https://github.com/leonmarienga/ML-thesis/blob/76280ef8f4c93ecc186145f973d3d751a1a27705/research/synthetic/shelf_life_routing/REPORT.md) | The near-first rule tied both delay-aware optimizers at 232 expected usable arrivals summed over 64 cells. Under longer delays it accepted 152 units versus 138, from the same 240 dispatched. | The near destination accepts every lot in the design, so reserve the longer-lived lots for the far route; this structure limits generalization. |

### 4.25 Baseline sensitivity across wildfire, lot routing and tabletop studies

: Table T27. Verified baseline diagnostics, with distinct limits for each use.

| Evidence or experiment | Result | Interpretation |
|:--|:--|:--|
| [Caldor incident bulletins](https://github.com/leonmarienga/ML-thesis/blob/ed925adf75940a0051a657972b25c6e0f6bb6a43/research/physical/caldor_archive_clocks/REPORT.md) | In six archived PDFs, the cover date follows the filename token by 31 days. At the 31 August example cutoff, filename ordering admits four later bulletins and changes the selected reported size by 72,091 acres. | A retrospective documentary mismatch. Neither clock proves original receipt, and the difference is not measured fire growth. |
| [Caldor infrared geometry](https://github.com/leonmarienga/ML-thesis/blob/d71c51806b5d58a1e9059b8ec2f39f9eece64174/research/physical/caldor_nirops_geometry/REPORT.md) | 21 dated perimeters and 20 transitions in one fire. Persistence averaged Jaccard 0.93258 and area MAE 8,312.84 acres. Additions and removals appeared in every transition. | Two published endpoints agree with the literal filename offsets. Forcing a common offset changes two gaps and one illustrative 26-hour pairing decision. This is an acquisition-order baseline, not external or prospective validation. |
| [Three-zone lot assignments](https://github.com/leonmarienga/ML-thesis/blob/19a72a8e5f2b222964119158ac72ea12a48d86f3/research/synthetic/non_nested_lot_routing/REPORT.md) | Both greedy rules fell below exact expected service in 44 of 72 non-nested cells and 21 of 24 complete-compatibility cells. The expiry-margin tie-break raised total held-delay usable receipts from 304 to 322 without changing the modeled expected objective. | Fictional stock, delays and quantities. Greedy failures also occur with complete compatibility, and the tie-break result does not certify field robustness or equity. |
| [Advice carryover rehearsal](https://github.com/leonmarienga/ML-thesis/blob/f046611236e87f3cad35d47435806a5c960ea2e1/research/followup_20261128/rq5_carryover_design/REPORT.md) | Across 1,296 assignments per fictional world, the parallel contrast averaged +10.16 percentage points. The balanced crossover averaged +2.28 points with adopter carryover and +15.76 points under the adverse carryover construction. With no carryover it matched +10.16. | The settings show the possible direction of design bias; they do not measure an effect of advice on actual participants. |

For Caldor, the overlap metric describes a large existing footprint. Mean additions were 8,419.08 acres and mean removals were 106.24 acres per adjacent comparison; the changes are differences between mapped interpretations, not direct evidence of land becoming unburned. The lot study's held receipts improve in 14 of 96 cells and tie in 82, so the result is sensitive to the modeled delay families. No result in this table changes the authorized historical funding model.

### 4.26 Evidence-admissibility comparisons for wildfire and hurricane records

Table T28 juxtaposes one authentic wildfire provenance audit, one synthetic comparison and one authentic fiscal audit. They answer different questions and are not combined into a model performance score.

| Evidence | Result | Boundary |
|---|---|---|
| Dadia 2022 satellite delineation ([exact audit](https://github.com/leonmarienga/ML-thesis/blob/46155adcecc685b0e56b5c8c96b0bc1ce182df69/research/physical/dadia_archive_clocks/REPORT.md); Copernicus EMS, 2022) | The PDF and vectors agree at printed precision: 1,178.2, 1,959.9 and 3,859.2 hectares. The first monitoring vector references missing source ID 5 despite matching area. Two apparent 24/48-hour matches cannot be used; the two linked editions are 71 h 10 min apart. | One incident. Coverage, pre-event image year and exact original availability remain unresolved. No fixed-horizon forecast was scored. |
| Fictional wildfire observation schedule ([exact audit](https://github.com/leonmarienga/ML-thesis/blob/a6d1f011ece18d73a49de931227dc22a6b2a1b55/research/synthetic/fire_observation_selection/REPORT.md)) | On the complete 24-hour target, persistence scores 35.83 versus 63.17 for the full-rate rule. In selectively observed 24-hour cases, the full-rate rule scores 59.11 versus 68.22 for persistence. The damped rule wins at 63.89 when reflight horizons mix 24 and 48 hours. | Lower absolute area error is better; all values are invented-unit expectations, not acres. The 36 factorial cells are not independent fires. |
| Irma 2017 procurement and roof activity ([exact audit](https://github.com/leonmarienga/ML-thesis/blob/bbb9cf0aa4227a3021900a678b1e0569c69ae358/research/funding_rl/irma_contract_scope/REPORT.md); U.S. GAO, 2018; USACE, 2017) | The audit distinguished five procurement amounts and five declaration candidates. Substituting the amounts for signed Mission Assignment targets would yield four different six-band labels. The earliest dated Florida roof count precedes the Jacksonville article date by 12 days. | No new signed targets, original receipt clocks or unit costs were established. Reporting categories and scopes differ. |

Table: T28. Admissibility results before model fitting, in three separately typed evaluations.

### 4.27 What changes across clocks, scopes and independent units

Table T29 reports three documentary checks and three fictional analyses in separate rows. None changes the frozen historical benchmark. For the 1992 documents, the archive compares agencies' estimated costs; it does not identify signed obligations.

| Evidence type | Verified result | Interpretation boundary |
| --- | --- | --- |
| Rhodes wildfire document versions | All 8 adjacent imaging gaps meet 24 h ±1 h. There are 0 matching image times 24 h ±1 h after a current-edition delivery; two exact current editions arrived after their next image. [Rhodes audit](https://github.com/leonmarienga/ML-thesis/blob/428a041f165d4d1b6ead7c9db9d33b01b293c2c8/research/physical/rhodes_delivery_clocks/REPORT.md) | One distinct incident with the same Copernicus production system as Dadia. No common support, original receipt or prospective score. |
| Earthquake exposure versions | No archived edition at +15 min for three selected earthquakes. The Morocco VIII+ modeled count is 2,956 at the release-marked edition, 1 at the 60-minute selection and 119,098 at 24 h. [USGS product audit](https://github.com/leonmarienga/ML-thesis/blob/600709d4746403ac153ed6e89ea253b6ae64bfa4/research/physical/pager_exposure_vintages/REPORT.md) | Estimates use their own map support. Release flags and update timestamps do not certify receipt, and model exposure is not observed humanitarian need. |
| 1992 DOD and Corps estimates | Cost tables reconcile to $558.894M across four locations and three storm episodes. Florida would map to band 4, 5 or 6 using the DOD, Corps or summed estimates, respectively, if those scopes were substituted for obligations. [GAO scope audit](https://github.com/leonmarienga/ML-thesis/blob/d2cfaacb183ee43564b0b2e997f5dd1d84b144a4/research/funding_rl/gao_1992_cost_scope/REPORT.md) | Estimated reimbursement-related costs are not comparable net signed obligations or certified bounds. No additional label. |
| Fictional runoff sensor errors | Difference-only intervals contain 30/30 totals under a large common offset, 24/30 with a changing offset and 18/30 with a shifted release rate. Wide independent bounds cover 24/30 in the shifted-rate condition. [Shared-offset replay](https://github.com/leonmarienga/ML-thesis/blob/aaf121305ed2b83428f3b6de7cd5660c81525958/research/synthetic/runoff_shared_offset/REPORT.md) | Factorial cells, not independent storms. Empty intervals and nonempty misses both count against containment. |
| Fictional coupled demand and access | At the same marginals, expected minimum fill for one fixed plan ranges from 50% to 75%. The plan remains optimal under the two expected objectives, though several plans tie under the worst expected result. [Allocation replay](https://github.com/leonmarienga/ML-thesis/blob/23b3d8f5033c5dfbf6caa78352e8cb29ff1377fb/research/synthetic/demand_route_coupling/REPORT.md) | No policy gain. Identical expected objectives can still conceal different worst-state service, and no actual deliveries were tested. |
| Fictional advice-study sampling | With one scenario, the chance of a nonpositive estimate is 50% at both 8 and 64 pairs; with 64 pairs and 64 independent scenarios it is 0.76% under this law. [Scenario replay](https://github.com/leonmarienga/ML-thesis/blob/6c29f045a19acaea22d52fedee1593dd168dd4a4/research/followup_20261128/rq5_scenario_generalization/REPORT.md) | No participants or empirical effect. Fixed-scenario findings cannot be read as generalization to new disasters. |

Table: T29. Edition, endpoint and dependence checks after the sealed Evidence Admissibility release.

### 4.28 Administrative visibility and the day-30 proposal

Table T30 separates evidence about what a source reported from evidence about whether a forecast feature or evaluation outcome can be admitted. These results supplement the historical comparison; no new funding target was admitted and no model was fitted.

| Check | Verified result | What remains unresolved |
| --- | --- | --- |
| Ian operations briefings, one 2022 storm | In three adjacent editions, the archived subscriber-feed times lagged the nominal cover clock by 25m15s to 44m49s. At the selected 6 and 7 October morning cutoffs, the cover clock exposed a new staging location or demobilization status earlier than the subscriber proxy. [Edition audit](https://github.com/leonmarienga/ML-thesis/blob/fd9a84fba67b24dcc35a419ea56273cd3843c6e5/research/funding_rl/ian_ops_vintages/REPORT.md) | A single collection proxy does not verify first publication or reader receipt. Status items are not distinct root assignments. |
| Helene Corps counts, one 2024 storm | Three documentary editions report 28, 34 and 34 open-plus-closed assignments. Calendar-only screening finds 0, 0 and 3 eligible editions by day 1, 7 and 30; strict admission finds 0, 0 and 0. [Count audit](https://github.com/leonmarienga/ML-thesis/blob/5d7e8846bbb0dafefd6ac077382bb7b90ae2baed/research/funding_rl/helene_mission_visibility/REPORT.md) | Missing original availability and complete declaration-linked lineage. The zeroes count admitted editions, not missions. |
| Fictional feature visibility shift | With exactly three latent missions per episode, the frozen count posterior's expected Brier loss rose from 0.1205 under unchanged visibility to 0.3508 under neutral visibility, 0.6384 when reversed and 0.2672 under uniform thinning; the constant prior scored 0.2500. [Exact replay](https://github.com/leonmarienga/ML-thesis/blob/754aa258d3a290d96d7aaff2e2a06b5fa94c0883/research/synthetic/mission_visibility_shift/REPORT.md) | The stipulated observation laws do not estimate visibility in any actual organization. |
| Fictional outcome maturity audit | The 16 complete cases show 83.33% recall. Compatible recall over all 24 cases ranges from 50% to 90%, even if the total number of unresolved positives is exactly four. [Exact enumeration](https://github.com/leonmarienga/ML-thesis/blob/78fad012cbfda020209c6814a80183744f163820/research/synthetic/selective_label_audit/REPORT.md) | Identification bounds under incomplete documentation, not a confidence interval or estimated FEMA performance. |

Table: T30. Mission-report timing, feature visibility and incomplete outcome verification.

### 4.29 What the reported averages conceal

The linked checks in Table T31 address different questions. One draws on paired authentic observations, three use fictional data or scoring, and one audits how a fictional comparison is exported. None enlarges the pool of independent mature funding outcomes.

| Evidence and unit | Result | Admission or interpretation limit |
| --- | --- | --- |
| Ellicott City, two storms and three matched reaches | A single gauge recorded 6.60 and 6.56 inches in three hours, while the mainstem crest fell by more than 3 ft and the three tributary discharge estimates rose by 9.09%, 28.57% and 85.54%. The shared rainfall scaling increased descriptive MAE from 1,230.0 to 1,246.5 ft³/s. [Reach audit](https://github.com/leonmarienga/ML-thesis/blob/c80d94d037d1d409dee70f2d167604a624df977c/research/physical/ellicott_gauge_support/REPORT.md) | Indirect peak estimates, not synchronized flows or independent forecast trials. The point gauge does not identify rainfall at each reach. |
| Fictional river connectivity and ponding | The fixed union forecast improves Brier loss over both deterministic controls in all three joint laws. At the 0.5 cutoff its warnings match the closed-connectivity control; one illustrative cell's occurrence probability ranges from 0.25 to 0.50. [Exact flood replay](https://github.com/leonmarienga/ML-thesis/blob/0fbff8fcb4ec6112e29f806ea66030a5a1a2f129/research/synthetic/flood_connectivity_ponding/REPORT.md) | Structural sensitivity, not a calibrated real-event warning interval. |
| Fictional integer allocations at four sites | All 80 feasible vectors yield 50% total fill. Under each district map, 11 of 20 tied optima leave a site unserved. A 40% site floor preserves every district optimum in this fixture. [Allocation replay](https://github.com/leonmarienga/ML-thesis/blob/ad0c77ef3e855880e068d023683656ed4ac4f40d/research/synthetic/geographic_fairness_support/REPORT.md) | Counts of optima, not frequencies of harm. No claim that a protection floor is free in other settings. |
| Fictional route demonstrator, exact shipped viewer | Twenty-four actual downloads per run matched the displayed data and scores recomputed under the fixture assumptions. JSON omits the site demands and stock semantics. A native sample plus a digest-bound companion manifest replays offline. [Browser and export audit](https://github.com/leonmarienga/ML-thesis/blob/bc9074693ee4f104056e405e4620e3fcaf524981/research/prototype/route_export_replay/REPORT.md) | One portable example, not a new general export format or a tested field application. |
| Fictional three-arm advice exercise, six matched scenarios | Hybrid exceeds human-only by 3.75 points and ties AI-only among the four matched completed rows. Across all assigned rows, compatible contrasts are −16.67 to +16.67 and −21.17 to +12.17 points, respectively. [Missing-final replay](https://github.com/leonmarienga/ML-thesis/blob/0aca809440ad785de94b1de94006f6d82dd0618a/research/followup_20261128/rq5_offer_completion/REPORT.md) | Identification ranges, not confidence intervals, real participant effects, or causal estimates of accepting advice. |

Table: T31. Evidence-support and missingness checks for physical comparison, service and oversight.

### 4.30 New tests of outcome membership, reference clocks and policy replay

Table T32 separates evidence about the historical record from tests of how uncertainty and state are represented. The fictional comparisons use stipulated cases. None of the historical checks supplied an eligible signed target for model evaluation.

| Evidence | Checked result | Interpretation limit |
| --- | --- | --- |
| Unresolved catastrophic membership, seven fictional episodes | The three mature tail cases favor the candidate by 20 fictional million units in paired MAE. The feasible full-tail contrast spans −50 to +70/3. One certified non-tail and one qualified high floor narrow it to −45 to −11, while the whole-roster contrast still spans −155/7 to +15/7. [Exact bounds](https://github.com/leonmarienga/ML-thesis/blob/97ed8b6ea3365d9a5452d00f3823e2ac44e2c2e7/research/synthetic/catastrophic_membership_bounds/REPORT.md) | Outcome availability changes both cohort and errors. This is not measured skill or promotion of the 20× candidate. |
| GAO Katrina accounting, four declarations in one 2005 storm | Four January 2012 Mission Assignment differences sum to $3.671 billion, matching both national table contrasts. At $50 million, three declaration snapshots qualify on this column versus four on total DRF obligations. [Source and reconciliation](https://github.com/leonmarienga/ML-thesis/blob/59063df50cc3381ccc055953514a2f9fbd56a876/research/funding_rl/gao_katrina_dr_snapshot/REPORT.md) | Rounded retrospective reconstruction, outside the fixed label window and without a complete signed ledger. The Florida rounded difference is not a certified zero. |
| Moore and Joplin, two historical tornadoes | First matched warning to touchdown gives 16 and 17 minutes. Respective reported city references give 36 and about 19 minutes; they do not denote identical geographic endpoints. Matching a different Joplin storm would give 27 minutes. [Clock audit](https://github.com/leonmarienga/ML-thesis/blob/1d1bde10c591fc135fb773b2393cf3936cc16c6e/research/physical/tornado_warning_reference/REPORT.md) | Bulletin issue is not receipt. The audited original validity windows do not prove continuous point-level coverage. |
| Offline allocation export, fictional fixture | Version 1 includes site demands, stock and scoring semantics. Across both browser widths 40 actual downloads and 1,358 slider payloads matched the replay; all 12 deliberately inconsistent controls failed verification. [Export and checker](https://github.com/leonmarienga/ML-thesis/blob/d3104d60a83bdae01df818f420b2b9e494f84a72/research/prototype/route_export_v1/REPORT.md) | Companion to, not a replacement for, the sealed viewer. These checks do not authenticate the source of an arbitrary file or verify actual deliveries. |
| Computed independent tabletop comparator, three fictional packets | All 729 replayed score cells matched the independent evaluator. The AI-only path did not change under altered hybrid scripts. In the all-point path its first-packet minimum was 27/64 versus 9/32 for the scripted unaided arm, but their equal-weight sums were 27/64 and 42/64. [Three-arm rehearsal](https://github.com/leonmarienga/ML-thesis/blob/3257bed7ff631b90476c5f5a548555187f685bdc/research/followup_20261128/rq5_integrated_rehearsal/REPORT.md) | Shared scripted cases are not independent replications or participant evidence. Equal packet weights are a fixture choice. |

Table: T32. Paired funding bounds, dated warning and obligation evidence, and independent prototype replays.

In the [Hurricane Harvey source audit](https://github.com/leonmarienga/ML-thesis/blob/3da974fd3327507f732003571fa1f3f7e2ea3199/research/funding_rl/harvey_funding_vintages/REPORT.md), one cyclone is associated with three documented accounting identities: Texas DR-4332, Louisiana EM-3382 and Louisiana DR-4345. The same September 2018 reporting cutoff is 401, 398 and 349 days after these respective declarations. The original FEMA vintage reconciles $5,895 million in overall Disaster Relief Fund obligations across the two listed major disasters. In the later vintage the corresponding prior-year total is $5,853 million. Harvey Operations is $240 million in the earlier report and $235 million in the later prior-year column. The GAO Mission Assignment figure of $264 million mixes actual and projected amounts; the EPA audit's $11.03 million is recipient expenditure. Neither changes the admission decision: no comparable signed label or bound was established. The reporting differences do not isolate any mission amendment.

On eight fictional episodes (12 declarations), the [paired coverage test](https://github.com/leonmarienga/ML-thesis/blob/f1d0562d9f46d53beb13058c200747efdb39df91/research/synthetic/paired_episode_interval_bounds/REPORT.md) narrowed the candidate-minus-baseline coverage contrast from −62.5 to +75 percentage points using separate marginal extrema to −25 to +50 points using shared outcome values. The attainable numerators are the integers −2 through 4 over eight episodes. This retains both signs. For example, identical intervals imply a zero paired difference even when neither method's individual coverage is known. An independent enumeration of boundary points, interior values and tails reproduced the fixture and 4,096 generated two-declaration cases.

### 4.31 Evidence keys, resumable decisions and saturated observations

Table T33 reports three related archival checks and two controlled experiments. The first three concern overlapping Katrina operations and do not increase the number of independent validation episodes.

| Evidence | Checked result | Interpretation limit |
| --- | --- | --- |
| Three original DR-1604 Mission Assignment actions | Nine reproduced forms contain three distinct initial records totaling $18.294 million, versus $54.882 million when duplicates are counted. The named approval fields say September 3, 2005; the printed obligation fields say September 13. [Action images and replay](https://github.com/leonmarienga/ML-thesis/blob/a17e36556ee5753bab105ab72777dc71cfca1b1f/research/funding_rl/dr1604_action_forms/REPORT.md) | Only the naïve sum crosses the $50 million threshold. Neither sum is a declaration-level target; no signed complete history or decision-time availability is established. |
| GAO shipment and receipt evidence | Approximately 220,000 meals were forwarded before a recall. Verified distribution-site receipt and a separate reconciled recalled quantity were not available; 359,600 regulatory-restricted rations describe a different quantity. [Typed receipt audit](https://github.com/leonmarienga/ML-thesis/blob/10368540f1b59ce4c88e008973b39cafaa52ea2c/research/followup_20261128/katrina_receipt_grain/REPORT.md) | Neither a shipment nor an unresolved recall establishes a route loss or service to households. |
| Performing-agency and FEMA crosswalk | Three of four narrative work descriptions have potential purpose matches in the Mississippi forms, with zero exact transaction joins. USAID and FEMA each mention 143 truckloads, but no matched destination receipts were identified. [Counterparty evidence](https://github.com/leonmarienga/ML-thesis/blob/aaafeba8bc37e4e33b02e873feddba1d648405b0/research/followup_20261128/usaid_katrina_crosswalk/REPORT.md) | The two reports can describe the same operation. Similar tasks and identical counts do not authenticate a signed funding action or an independent delivery. |
| Fictional three-arm transactional save | Nine ledgers restored at all 36 split points. All 81 forced process exits recovered the expected stock and row; all 27 committed retries avoided a second charge. [Restart experiment](https://github.com/leonmarienga/ML-thesis/blob/6c748ce4e0265ff9e9c5e496b671c612bafce40b/research/followup_20261128/rq5_restart_experiment/REPORT.md) | The volatile reset lost position at all 18 in-progress splits. This is local persistence testing, not authenticated study operation, power-loss testing or participant evidence. |
| Fictional peak transfer with known measurement caps | In the included family, a high-input training probe lowered ambiguous alerts from 24/36 to 0/36; an equally wide-range low-input probe did not. Before the probe the envelope covered 2/9 peaks under the omitted law, then rejected that law and emitted none of its nine forecasts. [Probe comparison](https://github.com/leonmarienga/ML-thesis/blob/98cefa6c945c032b9e9a99ee55936cdb0d8135b1/research/synthetic/physical_observation_cap/REPORT.md) | All 135 paired evaluation rows are artificial. Exact separation is conditional on the candidate family and noiseless observations; abstention is not predictive success. |

Table: T33. Record identity, verified receipt, transactional state and instrument range.

Two new case audits extend the transaction evidence without adding independent validation labels. [Hurricane Maria DR-4339-PR](https://github.com/leonmarienga/ML-thesis/blob/539c69f9b649d86956bc27adac2bd9be2a2e8840/research/funding_rl/maria_usfs_initial_actions/REPORT.md) yielded eight initial Forest Service actions totaling $8,615,244. Through September 27, sorting their eventual action amounts by request intake would show $5,561,572, but the obligation dates give only $2,061,572. The $3.5 million difference was obligated on September 28. Using print dates gives $2,053,672 instead: one $7,900 action was already dated September 22 but printed September 28. None of these clocks identifies first public availability. A staging location in Georgia did not alter the Puerto Rico declaration key.

For the [Maui DR-4724-HI subset](https://github.com/leonmarienga/ML-thesis/blob/9de66ee52c63a2bd6dc445a6d8f43d49f082021d/research/funding_rl/maui_usfs_action_versions/REPORT.md), 15 forms represented six Forest Service assignment chains. The six bases and nine subsequent adjustments reconcile to $353,266 in documented actions; summing each repeated cumulative field would instead give $742,476. Four actions had zero change and can still contain relevant administrative revisions. The recorded balance is not final reimbursement. A replacement link alone does not establish the predecessor's net balance, and neither set is a declaration-wide, fixed-maturity target or an independent catastrophic validation population.

The [Bellinge inlet pilot](https://github.com/leonmarienga/ML-thesis/blob/bb48c8bf5875430f978f24cf8df5e69a6d3ca037/research/physical/bellinge_aarslev_pilot/REPORT.md) retained 17,562 test anchors in 2017 and 16,477 in 2019 after requiring directly measured levels and complete rain windows. On those rows, persistence MAE was 0.34662 and 0.33492 cm; the level-history model gave 0.35404 and 0.35809 cm. Adding rain at the predeclared lag raised MAE to 0.35544 and 0.35926 cm. The equal-year paired change was +0.00129 cm, with descriptive block percentiles [+0.00072, +0.00197] cm. These differences are too small to imply a practical change, and the rain model was not promoted.

On the fixed wet subset, the level-history model beat persistence in both test years, but adding the primary rain feature still worsened it slightly. The longer assumed shift gave slightly lower whole-sample error than level history alone but still lost to persistence. Neither result justifies changing the predeclared lag. An independent numerical solver agreed with the regression predictions, validating calculation rather than the physical representativeness of the remote station.

### 4.32 Synthetic runoff peak and remaining storage

At fixed 24 mm depth, the average-rate proxy gave 66.67 L/s for all six storms; simulated peaks spanned 66.66–258.03 L/s. The reversed ramps had the same maximum intensity but produced 121.50 and 98.46 L/s. Moving from a contiguous pulse to a split pulse at the same depth and maximum intensity reduced the peak from 258.03 to 231.05 L/s. Both SWMM step settings agreed to the printed peak precision on these fixtures.

On the 12 jointly held combinations, the geometry-scaled linear model reduced peak MAE to 13.51 L/s, from 52.81 L/s for both the shared-memory model and the training-calibrated peak-intensity control. On the slow geometry alone, it lost to the mean-intensity proxy (26.67 versus 10.95 L/s). Despite satisfying the water-balance identity, it retained less than 0.001 m³ in each of those six slow cases, while SWMM retained 16.24–19.32 m³ at four hours.

On the separate 18-case test, peak MAE was 69.761 L/s for shared linear memory, 15.054 L/s for geometry-scaled linear memory and 0.109 L/s for the nonlinear reduction. Corresponding surface-storage MAE was 5.1733, 5.1733 and 0.0185 m³. The largest nonlinear errors were 0.207 L/s and 0.0416 m³. Two SWMM builds reproduced the ledger exactly. A separate implementation checked input and report pairs and recomputed the reduced trajectory with a midpoint integrator; this establishes arithmetic and integration consistency, not independent physics.

### 4.33 Forecast windows, reference elevations and shared delivery evidence

The [Helene outlook archive](https://github.com/leonmarienga/ML-thesis/blob/e8a4c20980b83125309709c2f01d39938fdd2168/research/physical/helene_ero_clock/REPORT.md) matched eight of nine figure panels exactly on the decoded issue minute and outlook day. Among those eight matches, six covered the full 24-hour heading; the last two covered 20 and 11 hours. The [raw bulletin crosswalk](https://github.com/leonmarienga/ML-thesis/blob/ab39ab8149a2e3aaa492d68cfcacf05ea95688bf/research/physical/helene_ero_text_clock/REPORT.md) corroborated the 19:30 UTC Day 2 bulletin issue time in both the header and body, while the decoded archive reported 19:31. Both evening horizons showed the same clock difference; the two morning records agreed. The raw time does not establish GIS identity or prove receipt. The final issuance preceded the selected weather-driven emergency endpoint by 6 h 43 min but followed the dam-release endpoint by 3 h 2 min. These are documentary clock differences, not personal warning lead or forecast skill.

The [Tampa Bay grid and datum audit](https://github.com/leonmarienga/ML-thesis/blob/3ad473a46e68f685d9141e1a3306527959e73426/research/physical/tbofs_datum_grid_gate/REPORT.md) reconciled 284 indexed locations across four archived runs over two storms. Zero-based bilinear indexing matched the stored coordinates, but did not verify the historic vertical reference. At the near-gauge grid point, hypothetical opposite signs of the datum adjustment differ by 0.7356 m. Forecast or observation heights were not scored.

In the fictional [paired receipt audit](https://github.com/leonmarienga/ML-thesis/blob/bb00ea0b933338da637b97ae43387539f6b8a477/research/logistics/paired_receipt_audit/REPORT.md), confirmation of a common four-crate receipt did not change the total difference. Under the shared-state stress assumption, a certified absence of that shipment changed the least-zone contrast from −4 to +3 crates to a range of 0 to +1 crate, leaving a tie possible. No single audit guaranteed a strict preference or exact tie across both possible reports under any tested support. The result depends on the stipulated transport states and measures no real service gain.

### 4.34 Equal probe rainfall, unequal runoff

The initially dry pervious catchment reached a sampled peak of 30.55 L/s. With the same probe six hours after a 20 mm antecedent storm, the one-day and seven-day Horton settings reached 52.39 and 72.44 L/s, respectively. Sampled runoff volumes over the fixed window were 20.08 m³ without prior rain and 52.97 and 101.92 m³ after wetting. Neither pervious antecedent-only run produced reported runoff during that window; the impervious half-hour control still carried 9.16 L/s at its start. The control separates persistent surface runoff from changes in infiltration capacity in these fixtures; it is not a hydrograph subtraction. Both solver builds gave identical 48-run ledgers, and the peak difference between numerical step pairs was at most 0.0236 L/s. These are model responses, not field transfer scores.

In the [Lucky Hills admission audit](https://github.com/leonmarienga/ML-thesis/blob/17a3cb7c26e232d256364f28cf96f2c68a7f120d/research/physical/walnut_gulch_lh104_gate/REPORT.md), two rain gauges fell in GIS unit 104, while Flume 104 lay 3.147 m outside that incremental polygon. The sum of unit 104 and the two documented tributary units 102 and 106 was 43,691.43 m², about 3.6% below the catalogued outlet drainage area. That difference leaves the exact historical boundary unresolved. SoilSCAPE node 1502 was inside tributary unit 102. Its granule catalogue and site-level documentation gave different start dates; the protected measurements and exact observation windows were not checked. No field event or measured soil, rainfall or runoff series was admitted.

### 4.35 Measurement support, episode separation and review outputs

On the existing [fictional SWMM reports](https://github.com/leonmarienga/ML-thesis/blob/11c7fdd81e8047b3a9b8b0afe91e38c48d82fc3f/research/synthetic/swmm_report_support/REPORT.md), 30-minute sampling missed as much as 56.31 L/s relative to the one-minute reporting grid across sampled phases. The sign of the six-hour antecedent-state contrast survived all tested shared phases, although its magnitude varied. At [NOAA's Charleston gauge](https://github.com/leonmarienga/ML-thesis/blob/1eba9502c0e0b74899f5071db06d76256e9d6e0a/research/physical/charleston_interval_gate/REPORT.md), all 96 common hourly heights exactly matched the six-minute source on the hour across two selected storms. For Idalia the six-minute peak reached 1.056 m above MHHW at 00:18 UTC, against 1.037 m at 00:00 in the hourly archive. Matthew's full-window peak comparison was withheld because ten six-minute values were inferred, despite the verified status of the product. These comparisons concern sample support, not continuous peaks or prediction errors.

The [October–November FY2027 discovery frame](https://github.com/leonmarienga/ML-thesis/blob/0523dbf287224c9bd574912ce7ce3810e74d17f8/research/funding_rl/forward_fy27_oct_nov/REPORT.md) obtained 68 area rows for 13 declarations in OpenFEMA, but the queried FEMA GIS representation returned none. All outcomes remain unopened and all 13 cases fail the strict admission gate. The Guam and Northern Mariana Islands records identify the same July 2026 Bavi episode on either side of the fiscal-year boundary, so they belong in a single conservative purge group. Other overlap pairs were not treated as links.

In the [sealed viewer audit](https://github.com/leonmarienga/ML-thesis/blob/025c8a4493fd5d646c2df75259221e73e4ac1107/research/followup_20261128/rq5_sealed_score_reconciliation/REPORT.md), all six displayed scores independently reconciled with the three fictional dispatch plans at two screen widths. The minimum served fraction was zero for every plan because the closed island still had positive demand. Weighted in-horizon service was 4.50 for the unaided script, 5.00 for the assisted script and 5.25 for the automated comparator. The 19-plan enumeration confirmed the optimizer's unique tie-break winner for this case. The result verifies the replay and scoring contract, not the behavior of participants or real relief delivery.

### 4.36 New evidence boundaries and structural sensitivity

**Table T43.** Selected source-admission and model stress-test results.

| Evidence unit | What the test establishes | What remains unverified |
|---|---|---|
| Sandy, New York declaration 4085 [Sandy USFS forms audit, with agency form references](https://github.com/leonmarienga/ML-thesis/blob/710bb90037d5822d59dfc9570cef379ddbcf8c0c/research/funding_rl/sandy_usfs_form_gate/REPORT.md) | Four initial mission forms identify distinct instruments from one previously examined episode. Only USFS-07 shows both a dated approval entry and a dated Section VII obligation action with an IFMIS marker. The action shown is $500,000 on 8 November 2012. | Complete amendments and offsets, signed declaration-level total at matched maturity, decision-time access, and independent catastrophic test evidence. |
| Washita ’92, 5–8 June UTC [Washita subdaily discharge reconciliation, with USGS series references](https://github.com/leonmarienga/ML-thesis/blob/d636f1815ecc0ec34a69f16ffc84ed93d992a255/research/physical/washita92_subdaily/REPORT.md) | Approved discharge records provide 289 of 289 expected quarter-hour samples at Cement and 287 of 289 east of Ninnekah. The respective sampled maxima were 710 and 1,950 cfs. The 05:00 UTC window is closer than the 06:00 window to both published daily means for 6 June. | Historical aggregation rule and release time, matched subdaily rain, hydraulic travel time, and performance on a held-out episode. |
| Migori River Bridge, 2026 [Migori evidence and companion route-state test](https://github.com/leonmarienga/ML-thesis/blob/f31d3d038564dec482ed37014c86db3c74c98c20/research/logistics/migori_route_evidence/REPORT.md) | The reproduced authority notice records a closure and advises an alternative. Subsequent reconstruction or detour accounts record distinct developments. Twelve separate fictional tests exercised receipt/effectiveness, contradictory notices and asset identity. | Current passability, reopening authority, class-specific capacity, exact historical receipt times, and humanitarian effectiveness. |
| Profiled runoff bounds [Profiled runoff uncertainty report and ledger](https://github.com/leonmarienga/ML-thesis/blob/7fad335bbbb73ba68a83d5c35aa6d15bcfb683b8/research/synthetic/runoff_profiled_bounds/REPORT.md) | In the alternative-rate world with bias inside bounds, a third reading reduced mean envelope width from 3.361 to 1.954 simulated units on the same 36 cases. Coverage was 36/36 by design. Outside the allowed rate family, the two-reading envelope covered 15/36 cases while its actual union covered 12/36. | Empirical calibration, an operating warning threshold, and performance on independent physical events. |

Under excessive sensor bias, the third-reading method deemed 34 of 36 cells infeasible. Both threshold calls in the two surviving cells were wrong. A consistency check therefore caught many failures without making the surviving cases reliable. Each designed world reuses the same 36 factorial cells; neither the five worlds nor the two Washita gauges increase the number of independent historical episodes.

The [Walnut Gulch audit](https://github.com/leonmarienga/ML-thesis/blob/acb75e1bf10087dc775a52ab2cbc4e103c656ec1/research/physical/walnut_gulch_pairing_gate/REPORT.md) matched Flume 6 to its catchment and located a July 2022 development hydrograph. Gauge operations, paired rainfall clocks and breakpoint-specific quality codes are still unresolved. A summary approval flag cannot be used to certify the sampled peak. No held-out physical result was calculated.

The [separate offline route evidence panel](https://github.com/leonmarienga/ML-thesis/blob/e3208cf87858aaf4dc6e7f52e557a413ff830bca/research/prototype/migori_evidence_panel/REPORT.md) keeps historical documents and a fictional timing exercise in distinct modes. In the fictional exercise, the reopening instruction is unavailable until receipt even when its effective time has passed. Three viewport sizes passed the offline checks. This tests the display of notices, not field logistics or user performance.

### 4.37 Deadline, demand and training-replay sensitivity

The [timed three-arm experiment](https://github.com/leonmarienga/ML-thesis/blob/499beb69bcbaf1eb84a250176d27be53992e9844/research/followup_20261128/rq5_fixed_time_budget/REPORT.md) replays six case orders and eight modeled delay vectors at each of five budgets. At budget eight, the shorter hybrid wait scored below the unaided policy in 36 of 48 settings and tied in 12. At budget ten, it did better in 42 and tied in six. At that latter budget, longer waiting increased the number of assisted finals from 54 to 60 but reduced timely finals from 144 to 108, and pooled service fell from 1,068 to 840 points. These are totals across a fictional factorial design rather than performance statistics for a sample of people.

The [paired demand fixture](https://github.com/leonmarienga/ML-thesis/blob/4acf37e05abec38205be861a24c9e4e727379ccb/research/synthetic/paired_demand_bounds/REPORT.md) resolved 686 of 7,840 fictional plan-and-demand comparisons into strict dominance that separate score ranges did not establish. In one case, the separate range for the difference was −10 to +80 percentage points, yet the same-demand range was +20 to +50 points. The [relative elevation fixture](https://github.com/leonmarienga/ML-thesis/blob/1a3bc6f6300e5ab17041fc5545024249d92a9010/research/synthetic/shared_elevation_offset/REPORT.md) kept mean wet area fixed but, at zero nominal clearance, assigned an all-six-cells probability of one third under the common error model and 1/729 under independent errors. These contrasts depend on their constructed feasible sets and error assumptions.

A [hash-locked offline training rehearsal](https://github.com/leonmarienga/ML-thesis/blob/caa60ccae2c37dcc920e9b21dfe9abeb17c31b51/research/reproducibility/fictional_forward_fold/REPORT.md) executed the unchanged forward-model function using 162 fictional records. It withheld 12, excluded two earlier records (an overlapping episode and an end date at the cutoff), and retained 148 for training. All 204 predictions across 17 variants remained exactly unchanged after replacing every held class and amount. This did not rerun the six-year historical pipeline; the full offline dependency set was not installed for this check.


### 4.38 Catastrophic screening and classification do not fail in the same way

Across the same 376 examined declarations, one was in Band 5 and three were in Band 6. Exact Band 5 recall was 0/1 in every arm. Band 6 recall was 0/3 for real-only training and for synthetic swaps, and 1/3 for matched exact repeats. The $500M+ average precision was 0.251, 0.133 and 0.420 respectively. That ordering is not validated on an independent cohort.

| Fixed 40-slot review task | True positives out of cases | Precision at this workload | Change in review list under swaps vs real-only |
| --- | ---: | ---: | ---: |
| USD 200M or more | 4/4 for each arm | 4/40 (10%) | 7 replacements |
| USD 500M or more | 3/3 for each arm | 3/40 (7.5%) | 6 replacements |

At 22 review slots for the USD 200M threshold the respective catches were 3, 2 and 3 for real-only, repeats and swaps. At 13 slots for USD 500M they were 2, 3 and 2. These sensitivity examples show why a fixed workload is part of any screening claim and cannot be chosen to maximize apparent performance. [Pinned scores and original comparison](https://github.com/leonmarienga/ML-thesis/blob/bcad4b11ec057a232aba0a224a39e4c76a01ec4f/research/funding_rl/tail_state_season_swap/REPORT.md).

In the separate [upper-limit analysis](https://github.com/leonmarienga/ML-thesis/blob/140b7366b4c6a47c24e91ab9b44387db0c382202/research/funding_rl/upper_episode_calibration/REPORT.md), the four raw/scaled declaration/episode arms covered 279–283 of 308 eligible held declarations, but none covered any of nine at or above USD 50M. This comparison begins in FY2020 to permit earlier archived residuals; its denominator does not match the 376-case screen.

In the [synthetic allocation stress test](https://github.com/leonmarienga/ML-thesis/blob/39acf689415a86ae24a20e4d2ef08b280345036a/research/synthetic/rq4_weight_robustness/REPORT.md), after a 25% in-horizon yield shock the efficiency solution led max-min on overall coverage by 0.687 percentage points at equal weights. Allowing any case to receive twice its original weight permitted a worst margin of −0.008 points; preserving regime shares gave +0.118 points under the same cap. The result uses fixed plans, common case weights, and 48 existing artificial worlds. It gives no estimate of the mix or frequency of real disruptions.

### 4.39 Longer-lead transfer within one archived episode

Without an imposed delay, at one hour the local trend achieved 18.89 cfs mean absolute error versus 38.96 cfs for square-root transfer and 49.81 cfs for persistence. At three hours the corresponding errors were 118.31, 71.56 and 146.10 cfs, and at six hours 388.13, 183.08 and 308.28 cfs. Square-root transfer beat persistence in all nine lead-by-delay cells, but the ranking was not invariant. At three hours of imposed delay and a one-hour lead, a post hoc local trend extrapolated over the full lead plus delay scored 130.36 cfs versus 137.16 cfs for the best upstream rule. The 2,259 comparisons are overlapping slots in one already examined episode. The two site records and the many slots do not constitute independent events. [Complete error comparisons and reproduction](https://github.com/leonmarienga/ML-thesis/blob/63205dc140a04c63e11a7125c1b9f2c08abe70e0/research/physical/washita92_flow_increment/REPORT.md).

### 4.40 Accounting, cadence and service support

| Observation problem | Verified result | Scope limit |
|---|---|---|
| [Andrew source audit](https://github.com/leonmarienga/ML-thesis/blob/0e0ff4cb0483061d2e8b5ec423bbf64c7e65feb3/research/funding_rl/andrew_1992_accounting/REPORT.md) (historical source gate) | The Corps annual report gives USD 464M of FEMA spending authorization for the storm response. A GAO table gives USD 418.406M in estimated Corps costs over Florida and Louisiana. | The arithmetic gap does not identify a balance or a correction. The two declarations are one storm; no signed target or band is admitted. |
| [peak-cadence experiment](https://github.com/leonmarienga/ML-thesis/blob/a5c55262dedc705d64365426eabb28e92661a748/research/synthetic/peak_clock_alias/REPORT.md) (fictional physics) | In 320 pulse/cadence/phase cases all exact interval means preserved volume. At hourly cadence their maxima missed all the tested instantaneous threshold positives. Hourly point samples reversed 185 of 360 ordered peak pairs under matched phases. | This is not a field detection rate. A mean remains the correct measure of an interval average, not an interchangeable peak label. |
| [district service certificate](https://github.com/leonmarienga/ML-thesis/blob/e8a25aa4de68d3736dfc5287e6853d5e2f60b517/research/synthetic/district_service_certificate/REPORT.md) (fictional logistics) | Of 38 district-level passes, one guaranteed the half-demand floor at all constituent communities, 24 were infeasible at community level, and 13 were unresolved. The complete grid contains 650 district receipt cases. | Known capacities, denominators, commodity and endpoint are part of the fixture. These cases do not estimate the number of real communities unserved. |

### 4.41 What survives incomplete verification

In the [fictional probability audit](https://github.com/leonmarienga/ML-thesis/blob/4bdeede36db2dbf35e8e03428f15cb781be78711/research/synthetic/brier_partial_labels/REPORT.md), the verified-only paired Brier difference (A minus B; negative favors A) was −0.106667. The full-roster difference could range from −0.238611 to +0.105833. Restricting the unknown positive count to one or two narrowed the lower endpoint to −0.160833 but did not settle the direction. The independent check reproduced all 33 endpoint sets. In the [separate fictional workload audit](https://github.com/leonmarienga/ML-thesis/blob/321dbc1577c457f9666ee6f13f3f77659e72b467/research/synthetic/paired_review_budget/REPORT.md), bounds agreed with enumeration in 280 checks; separate marginal subtraction was wider in 143. At five reviews, the verified labels alone favor B by one hit, but the full-roster paired hit difference can be −2 to +1. At seven reviews the queues contain the same episodes and their hit differences are exactly zero. This is not evidence for a preferred workload.

The [Washita archived resampling comparison](https://github.com/leonmarienga/ML-thesis/blob/acdba562e0a4ca4fda18f71dcd867fd56a124883/research/physical/washita_peak_support/REPORT.md) matched four point phases and the four-sample mean on 72 and 71 complete UTC hours at the two gauges. Maximum hourly means were 704.5 and 1,935 cfs versus native archive maxima of 710 and 1,950 cfs, respectively. The roughly 0.77% differences here are within one already examined episode, not a population estimate. The [Ahero bulletin ledger](https://github.com/leonmarienga/ML-thesis/blob/7a0fbdb4af21c1e78c334d228d004a0698522e3c/research/authentic/ahero_sampling_support/rain_archive/kmd_daily_clocks/REPORT.md) shows a different temporal mismatch: four nominal 09:00–09:00 local station reporting periods each span 18 hours of one UTC day and six of the next. The documents do not identify exact receipt, a bridge warning, or a defensible same-window match to daily CHIRPS area averages.

The [district receipt inspector](https://github.com/leonmarienga/ML-thesis/blob/c7330c0774732dc83811adfdb2628223196b23d5/research/prototype/district_receipt_inspector/REPORT.md) now exposes the conditional community coverage verdict for fictional district inputs. Independent checks enumerated 650 valid cells and 2,392 invalid combinations; the offline browser exercises keyboard use and narrow and wide widths. The verification concerns software behavior on constructed cases, not actual service or human decision effects.

### 4.42 Historical review coverage and three limits on evidence admission

**Review coverage at matched declaration workload.** The same 376 archived declarations in 325 episode groups included 13 positive declarations from 11 groups.

| Information available as represented in the archive | Declaration alerts | Distinct episodes reviewed | Positive declarations found | Positive episodes directly found | Positive episodes touched by any alert |
| --- | ---: | ---: | ---: | ---: | ---: |
| Declaration metadata | 40 | 31 | 11/13 | 9/11 | 10/11 |
| Declaration action-date proxy | 40 | 30 | 11/13 | 9/11 | 10/11 |
| +72-hour action-date proxy | 40 | 33 | 13/13 | 11/11 | 11/11 |

The later proxy added two direct detections relative to either earlier arm, but one of those episodes had already been touched through a lower-dollar declaration. The earlier work located both additional declaration hits in FY2022. These are alternative summaries of the same previously examined, retrospective annual batch, not replications or a calibrated live queue. [Timing and episode audit](https://github.com/leonmarienga/ML-thesis/blob/733971ac1787e976fd90a49ba5453c868a06e790/research/funding_rl/timing_episode_review/REPORT.md).

**Wildfire record identity and accounting.** DR-4344, declared October 2017 (FY2018), has an archived target of $749.21 million. DR-4407, declared November 2018 (FY2019), has $60.58 million. Both joins in the damage pilot were correct. A GAO cost snapshot for each declaration was taken at 537 and 139 days respectively. A discrepant snapshot is not a replacement signed-obligation label; using the first snapshot would change its band under the revised billion-dollar cutoff. [California fire accounting audit](https://github.com/leonmarienga/ML-thesis/blob/e8e918d6b23fa075d5f83e864f56d3e974626cfc/research/funding_rl/california_fire_identity/REPORT.md).

**Infrastructure observations and streamflow verification.** Fiona's FCC snapshots record 748 of 2,498 and 614 of 2,522 sites out, with 676 and 532 attributed to power. The changed denominators do not establish a restoration count. For Maria, radar acquisition on September 21, reported delivery to FEMA on September 22 and the September 26 NASA catalogue date describe distinct steps, not a single public release time. Big Dry Creek's independently checked archive provided 754 of 960 common decision slots, below the prespecified 864. No streamflow skill score was calculated. [Puerto Rico communications and delivery audit](https://github.com/leonmarienga/ML-thesis/blob/472f553fc2dae15dc4f5bb6304f6969d46443c12/research/authentic/puerto_rico_comm_dpm/REPORT.md); [Big Dry Creek coverage gate](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md).

### 4.43 Streamflow support and skill, and assignment-source exclusions

**Table: Selected streamflow cases at three-hour lead and one-hour imposed delay.** Errors are mean absolute error in cubic feet per second on each case's own common panel. The rows are not a pooled ranking.

| Event and transfer scope | Common slots | Persistence | Local trend | Square-root transfer | Interpretation |
| --- | ---: | ---: | ---: | ---: | --- |
| Little Washita, June 1995, same network | 576/576 | 387.58 | 448.01 | 368.06 | Beat both here; same network as 1992 |
| Big Dry Creek, September 2013, separate network | 754/960 | Not scored | Not scored | Not scored | Failed locked support; not negative skill |
| Llano, October 2018, separate network | 367/384 | 23,067.03 | 23,198.42 | 17,873.06 | Beat both here; not all lead–delay settings |

Llano retained 96, 96, 87 and 88 slots by local day; the longest missing run was 0.25 hours. At the primary setting, unit and full-area scaling recorded 17,698.84 and 18,390.61 cfs. Unit scaling did slightly better than square-root scaling there, but was not substituted. Square-root transfer lost to persistence in all three six-hour settings; local trend was better at one hour with no imposed delay. Independent SQL replay agreed on support and 315 numeric metrics. [Washita replay](https://github.com/leonmarienga/ML-thesis/blob/ff684c90bde6dcf98aaa4c966c5f8ae66c5835f3/research/physical/washita95_transfer_gate/RESULTS.md); [Big Dry Creek replay](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md); [Llano locked replay](https://github.com/leonmarienga/ML-thesis/blob/315ba2094d95ba0441c4f76d502a467526b17b4a/research/physical/llano18_transfer_gate/RESULTS.md).

**Assignment evidence audit, not a funding fit.** The 16 public USACE quantities across five activities were withheld from early modelling: public reporting, workload stage, and linkage to an initial signed assignment were insufficient. For example, poles received are not poles installed. One Maria mission's displayed planned duration changed from 33 days to 185, then to 173, later reaching 263; one revision lacks dates. The first dated action was already beyond declaration plus 72 hours. The example is not measured recovery time. Among six selected Maui mission IDs, two documented chains crossed the illustrative obligation threshold of 100,000 US dollars; the cause of each remained unknown. These scoped findings neither estimate transition rates nor validate a new predictor. [USACE workload audit](https://github.com/leonmarienga/ML-thesis/blob/c72882f713b7f26d3772230f05c46ef60c466ec5/research/authentic/usace_activity_workload/REPORT.md); [GAO schedule audit](https://github.com/leonmarienga/ML-thesis/blob/354ebb89def36347aa3cfa9726807ac6ac86adfb/research/authentic/mission_duration_vintage/REPORT.md); [Maui form audit](https://github.com/leonmarienga/ML-thesis/blob/4a1777f66780d9f80e560de5b52f989bda1cb450/research/funding_rl/mission_installment_admission/REPORT.md).

### 4.44 Implementation checks for evidence comparison and case registration

| Component | Test result | Limit of the result |
| --- | --- | --- |
| Offline model comparison | Deterministic HTML build and seven tests of the embedded script. The verified review-budget panel keeps 40 retrospective reviews per arm across all years; variable argmax alerts remain separate. | No working real-browser run or private deployment was verified for this build. |
| Local aggregate CSV preview | A restricted schema preserves missing values and prevents imported rows from changing the verified panels. The interface rejects a stated period after FY2024. | A stated fiscal year and an aggregate file format do not authenticate provenance. No protected input may be selected. |
| Fictional case register | Ten CLI tests passed. Eight scripted slots cover four cases each; each arm fills 16 case-position and 12 distinct directed predecessor cells. It registers four AI-only replay slots without running them. | No actual case content, controller output, human observation or effectiveness result. |

Across all 10,626 four-sequence sets drawn without replacement from the 24 possible orders, 24 balance case position and just six also balance immediate predecessor. Four cyclic rotations fill the 16 positions but represent only four of the 12 directed predecessor pairs in an arm. These counts describe the rehearsal design and do not estimate a human learning or fatigue effect. [Model viewer tests](https://github.com/leonmarienga/ML-thesis/blob/51bc3fae1b989899881876c25df6e989a51d1d48/research/software/comparison_viewer/REPORT.md); [case-register verification](https://github.com/leonmarienga/ML-thesis/blob/d0255af1467d227e5abdb172bd71e01d74e46355/research/followup_20261128/rq5_case_bank_register/REPORT.md).

### 4.45 Additional evidence boundaries and comparator outputs

| Evidence check | Verified result | Limit |
| --- | --- | --- |
| Regulated Lehigh archive | The public metadata identify a downstream discharge series that includes a tributary despite an upstream gauge location. September 2021 composite processing was not verified; continuous rows were not opened. | No coverage or skill estimate. |
| Fictional tributary transfer | Fixed gain-matched transfer beat both controls in 18/21 distinct worlds at the 3-hour horizon and 1-hour delay; 4/7 with 6-hour travel lag. | Designed worlds, not independent field events. |
| Initial Maui workload | Public records described a pre-assignment site assessment, interim school plans, and later procurement and delivery. Neither the school nor temporary-power lead supplied a matched initial quantity. | No new funding predictor or contractor price effect. |
| Four reset-case rehearsals | Worst-zone coverage improved over priority-greedy in three cases without reducing total units delivered; both served zero in the closed zone. 196 feasible case-plans independently checked. | No human-only, hybrid, or field comparison. |
| Paired recall with missing outcomes | In the asymmetric fictional example a verified-only +25-point gap becomes −9.09 to +33.33 points as unknown labels vary. | Sharp bounds for the fixed roster, not sampling uncertainty. |

[Lehigh exclusion](https://github.com/leonmarienga/ML-thesis/blob/0ec791c2e4435d9da7b348a06aff0a349708d266/research/physical/lehigh_ida_transfer_gate/LINEAGE_DISPOSITION.md); [hydrograph replay](https://github.com/leonmarienga/ML-thesis/blob/defed0cd1661fcbd5e4c913adaaf4a848a5ebf51/research/synthetic/tributary_transfer_stress/REPORT.md); [Maui trace](https://github.com/leonmarienga/ML-thesis/blob/8d60d42399f453c914c3d3093ffa0213f3600b86/research/authentic/dfa95_request_linkage/MAUI_SCOPE_CLOCKS.md); [allocation replay](https://github.com/leonmarienga/ML-thesis/blob/b50288eec6bc9320b5063994db79da6980f37205/research/followup_20261128/rq5_reset_comparator/REPORT.md); [uncertainty replay](https://github.com/leonmarienga/ML-thesis/blob/5096a473017ff0193d878938ce72b9d4390c7986/research/synthetic/paired_recall_missing_outcomes/REPORT.md).

### 4.46 Archive overlap, specialist shift and tied plans

The [two post-fire catalogs](https://github.com/leonmarienga/ML-thesis/blob/9321ebfea1b34e8fe8a3882c5c61dfe36e6cda87/research/physical/postfire_debris_flow_admission/RELEASE_OVERLAP.md) list 17 and 18 fires, with four shared entries and 31 unique catalog keys. Six fires with 2021–2022 ignition dates were present only in the newer deposit relative to the earlier 17-fire deposit. They are candidate leads, not independent validation: neither the full 25-fire study frame nor the exact later calibration membership was established at the observation level, and no held physical outcomes were scored.

In the [fictional sector study](https://github.com/leonmarienga/ML-thesis/blob/fadb6c757ddae28541eaee62c0086780ac33c3f6/research/synthetic/sector_partial_pool_transfer/REPORT.md), mean absolute errors for pooled, separate and partially pooled estimators were respectively 1.139, 1.145 and 1.142 under homogeneous rates; 1.343, 1.145 and 1.166 under stable sector contrasts; and 1.326, 1.758 and 1.643 after reversal. These are arbitrary cost units. Under reversal, the pooled estimator beat both alternatives in 99 of 100 seeded replications. This is a designed shift stress, not independent procurement evidence or a rule for when to switch estimators.

The [two scorer entry paths](https://github.com/leonmarienga/ML-thesis/blob/f161feb4027c4207ef60e4ec6a8d37ce620bdf4a/research/followup_20261128/rq5_scorer_bridge/REPORT.md) agreed on all 12 scripted plans. Two optimized rules attained the same total and worst-zone fraction in all four cases but chose different allocations in two: 3/3/0 versus 2/4/0 under closure, and 1/2/2 versus 1/1/3 under a route cap. For the second case, both worst-zone fractions were 20%. Identical primary metrics did not establish identical assignments or treatment exposure.

### 4.47 Admission outcomes and controlled metric contrasts

| Check | Supported result | Limit |
| --- | --- | --- |
| [Post-fire case identity](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/physical/postfire_debris_flow_admission/PAPER_CASE_ADMISSION.md) | Of 12 fires in the published 2026 recovery comparison, four occur in both releases, three only in the older release, four only in the newer release, and one in neither. Dixie is already a published evaluation case. | Five recent catalog leads remain unverified. The catalog screen does not reconstruct the original training or full earlier study roster. |
| [Severe-storm footprints](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/physical/severe_storm_footprint_admission/REPORT.md) | The 2026 NOAA composite contains hail coverage beginning in October 2020, after the targeted ground-report program ended in 2015. Its hail footprints derive from radar estimates; its tornado footprints depend on existing survey or event records. | No direct hail overlap, independent validation, measured damage or original receipt proof. |
| [Portola discharge](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/physical/portola_regulated_gate/REPORT.md) | NOAA's MFTC1 links directly to modern DWR gauge MFP. Hourly and 15-minute plot feeds have distinct identifiers. NOAA documents the 2019 change from local stage to NAVD88. | Historic USGS daily discharge through 1980 does not supply modern observations. No forecast skill checked. |
| [Fictional timed screening](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/synthetic/unequal_review_time/REPORT.md) | Three alerts took 15 minutes. Under a 10-minute cap the nominal optimizer beat risk ranking 1.60 to 1.55 in expected detections; with shifted risks the same choices scored 1.31 versus 1.59. | No measured review times or actual attention cost. The archived 40-alert test matches count, not time. |
| [Fictional two-round dispatch](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/synthetic/two_stage_coverage_floor/REPORT.md) | A floor of two units per zone lowered expected final minimum from 3.2 to 2.4 with the planning law. When access asymmetry reversed, it raised this expectation from 1.2 to 2.4. | No authentic demand deadlines, delivery or benefit. Native replay is restricted to this and the fictional sector study. |
| [Fictional band refinement](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/synthetic/hierarchical_band_scoring/REPORT.md) | With parent probabilities fixed, end-to-end child log loss fell from 1.568958 to 1.505875 without changing coarse or fine top-choice accuracy or upper-parent Brier score. The parent of the single most probable child need not be the most probable parent after summing child probabilities. | No real funding or agency labels. Raw accuracies for different target partitions answer different questions even when the number of cases is unchanged. |

The [clean native verification](https://github.com/leonmarienga/ML-thesis/blob/ee86df5625bd2f8c5cef470593cac864065411f0/research/synthetic/native_transfer_replay/REPORT.md) independently checked 20 conditional dispatch optima, 12 first decisions, six rescored decisions and 900 fictional sector error values. It did not rerun full training or the Jupyter kernel.

### 4.48 Verified definitions and remaining source gaps

| Check | Observed result | Scope of verification |
| --- | --- | --- |
| [Archived target-blind training source](https://github.com/leonmarienga/ML-thesis/blob/43d914c56a9af0f30ad442e744b5f8350b346d7b/research/funding_rl/target_maturity_source_audit/REPORT.md) | Class labels for fitting are selected by earlier, separate event identifiers and the held labels are joined for scoring after prediction. The code does not verify whether each earlier training label's financial edition existed at the training origin. | Source audit plus fictional sensitivity only; no concrete historical late label was identified. |
| [Upstream held-evidence check](https://github.com/leonmarienga/ML-thesis/blob/43d914c56a9af0f30ad442e744b5f8350b346d7b/research/funding_rl/upstream_leakage_fixture/REPORT.md) | In a constructed example a direct label mutation passed despite a later field entering the prediction; only a fresh rebuild exposed the dependence. A stale cache concealed it. | Illustrative failure mode; not an empirical defect demonstrated in the archive. |
| [Archived comparison bands](https://github.com/leonmarienga/ML-thesis/blob/43d914c56a9af0f30ad442e744b5f8350b346d7b/research/software/comparison_band_contract/REPORT.md) | All 36 labels and 90 per-band cells agreed with the archived aggregate. Band 6 uses $500M, not the later $1B definition. Identical old confusion matrices can produce different revised tail recall. | Static arithmetic and fictional counterexample; no newly verified revised recall or browser behavior. |
| [Colorado ground hail source](https://github.com/leonmarienga/ML-thesis/blob/43d914c56a9af0f30ad442e744b5f8350b346d7b/research/physical/cocorahs_hail_admission/REPORT.md) | Fifteen time-stamped Larimer County reports include thirteen numerical local maxima. The evening of July 20 local maps to July 21 UTC. | Ground report discovery; exact NOAA comparison files and historical observation availability were not established. |
| [Swiss hail observation support](https://github.com/leonmarienga/ML-thesis/blob/43d914c56a9af0f30ad442e744b5f8350b346d7b/research/physical/entlebuch_hail_support/REPORT.md) | In one storm, nearby sensor, drone imagery and radar estimate had different spatial supports and yielded different threshold flags. | No radar error could be attributed from those differences alone and no independent episode skill was measured. |

### 4.49 Evidence availability, screening and delivery stress tests

| Check | Verified result | Scope |
| --- | --- | --- |
| [Sebring bulletin editions](https://github.com/leonmarienga/ML-thesis/blob/850b06491b7e1c38e1f41663fc93e915032e933b/research/physical/ian_uscrn_hourly_reconstruction/REPORT.md) | Numeric values for 9 of 24 hours in the corresponding next-labelled bulletin, increasing to 12 of 24 across all inspected editions. The matched total was 15.1 mm in both series, despite two revised hourly values. The current complete annual window totals 20.7 mm. | One authentic point and day, not a verified issue-to-receipt record or an independent storm-level result. |
| [Screening multiplicity](https://github.com/leonmarienga/ML-thesis/blob/86b99180708e565721d60a36c5a45a3aaea91fae/research/synthetic/screening_search_no_loss/REPORT.md) | With 32 positive episodes, 32 independent fictional search blocks at 90% true recall give a 67.31% chance of finding a zero-loss rule. A single locked rule gives 3.43% on a fresh equally sized sample. | Exact constructed probabilities, not the project's effective search size or an empirical recall estimate. |
| [Request replay](https://github.com/leonmarienga/ML-thesis/blob/12d6adb41628dec7df8bdd776403052103ef071d/research/synthetic/request_revision_order/REPORT.md) | In 24 replay orders of one fictional log, revision-aware processing supplied eight useful units in every replay. Last-processed overwrite supplied eight, six or two in 6, 12 and 6 replays respectively. Both dispatched eight. | These are permutations of the same records, not independent worlds or operational rates. |
| [Truck-to-boat handoff](https://github.com/leonmarienga/ML-thesis/blob/b831ee71986eba9b39bc6e4e9c10769ae2875ccb/research/synthetic/handoff_window_capacity/REPORT.md) | With two units of handling per window, loss of the first window changes total useful delivery from six under the nominal policy to eight under the stress-aware policy; the remote destination receives two under either policy. When both windows are usable, total remains eight but minimum coverage falls from 4/6 to 2/6 under the stress-aware policy. | Fictional comparison with fixed demand, no emergency redirection and no observed carrier or receipt records. |
| [Alternate-interpreter replay](https://github.com/leonmarienga/ML-thesis/blob/d2c8e731e4e28150372fb09a926b4ee1c9240863/research/manuscript_hydrology/comparison_portability/REPORT.md) | Exact sealed archive replay on CPython 3.13.5 and Node 24.24.0 matched all 21 checked code-cell outputs; four copied mutations were refused. | Alternate-interpreter replay only, not a fresh Jupyter-kernel run, browser acceptance, or full model retraining. |

### 4.50 Outcomes of the provenance and transfer checks

| Evidence | Result and interpretation limit |
| --- | --- |
| [Wildfire assignment chains](https://github.com/leonmarienga/ML-thesis/blob/f50ce3d714272b69cff90afcc9d6a0cda0bbc43f/research/funding_rl/wildfire_2007_assignment_chains/REPORT.md) | Eleven audit entries from two 2007 wildfire capability chains show cancellations and subsequent funding. The aeromedical major-declaration entries net to $400,000 within the audit table, whereas the two documented bills total $363,630. Neither subtotal admits a complete declaration label. |
| [Joplin financial provenance](https://github.com/leonmarienga/ML-thesis/blob/6cde467b2ececd50309b6b3ac632e381f94adb74/research/funding_rl/joplin_1980_assignment_scope/REPORT.md) | The official May 2011 amendment identifies DR-1980 for the Joplin area. An emergency identifier from a later record actually belongs to Louisiana in 2005 and is rejected. Mission totals from different Corps sources, city cost and debris contract awards cannot be pooled as net obligations. |
| [Mendocino bulletin clocks](https://github.com/leonmarienga/ML-thesis/blob/25473b1b0f5a03bbbcd97643a2881b4379dd6e01/research/physical/mendocino_tsunami_issue_clocks/REPORT.md) | Separate list and display times differ by 82, 62 and 51 seconds in three editions. Their use changes the selected bulletin at the specified cutoffs. Forecast arrival offsets are not observed warning lead. |
| [Runoff calibration support](https://github.com/leonmarienga/ML-thesis/blob/1f84e105fb95694ee4ab50511f2438bc95f910d1/research/synthetic/runoff_transfer_support/REPORT.md) | In the constructed low-support shifted cell, source shrinkage reduces mean absolute error from 3.683 to 3.500, but worsens it in the other three matched cells. The fixed source is better under the extra-flow generator despite omitting that response, illustrating how parameter error can offset structural error on a finite grid. |
| [Limited review under shift](https://github.com/leonmarienga/ML-thesis/blob/a871df5d679a1393fdd3192d762830a432d495a7/research/synthetic/review_loss_capacity/REPORT.md) | Picking cases nearest an even event probability gives expected loss 3.204 nominally and 5.185 with shifted scripted review, versus 3.670 for automation alone. A shifted-regime improvement from worst-case selection is small relative to its nominal cost; these are assigned costs and error rates. |
| [Word and PDF navigation](https://github.com/leonmarienga/ML-thesis/blob/4daab009febaebf7adea72061d3a160e02a19c97/research/manuscript_hydrology/comparison_document_navigation/REPORT.md) | In the unchanged sealed documents, two PDF parsers agree on 530 link annotations, Word resolves its 67 internal link names, and both formats encode the same 325 distinct HTTPS targets. This is structural QA, not validation of external pages, browser or kernel behavior. |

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

Bellinge illustrates two separate ways in which an apparently suitable source can fail. Cleaning can move future information into a past label; replacing that source with a correctly trailing accumulation can repair the measurement-window problem without proving contemporaneous availability or improving forecasts. The archived test concerned one inlet, one remote station and mostly dry, overlapping anchors. Its negative result is not a rejection of local rainfall, longer lead times or hydraulic models, and 2019 is not a fresh external confirmation for the thesis. Sewer level is also not a measured surface inundation, unmet need or service outcome.

The synthetic runoff studies establish two checks for reduced physical models. Peak error can improve while recession remains wrong, even when both models conserve the same total water. Close agreement with a simulator derived from the same overland-flow law is an internal consistency result. The test forcings were known, the surfaces were deliberately loss-free, and the validation quantities were simulated overland runoff and surface storage. Neither pipe discharge nor Bellinge inlet level was a target. Treat the reduction as a controlled implementation check before testing infiltration, depression storage, connected catchments and independently observed responses; do not use it as evidence about flood impacts, obligations or resource need.

### 5.2 What the archived forecast comparison reproduces

The result shows a point-error disadvantage for the ensemble median in six selected storm hours, not for the full probabilistic product. A central span can include a gauge value even when its center underestimates flow. The inclusion count is not evidence of calibration, and the common forecast provider and prior knowledge of storm summaries preclude a claim of blind validation. The retrospective NWM results and the CNRFC archive address different questions and should not be pooled. A prospective study would require independently selected episodes, original issue and receipt evidence, operational observation vintages at the forecast cutoff, and a proper probabilistic score. Current HEFS guidance distinguishes regulated hourly 30-day exports from daily 365-day exports that omit regulation effects; this prevents treating those products as interchangeable but does not independently establish the historical processing or release time of a particular file.

Computational precision also limits a reproducibility claim. Two targeted replays resolved numerical drift under the original NumPy CPU feature mask without changing the declared comparison rules. That evidence supports reproduction of the affected objects, not fresh independent predictive validation. The exact delivered review ZIP also passed a clean reader-side audit, but its six funding notebook cells replay archived results from separately staged evidence. Neither check is a clean retraining of all thesis models.

The HADS audit makes the timing problem more specific: a station message can support event-time and heading-time reconstruction without supplying the forecast target quantity or consumer receipt. A stage-to-discharge conversion would require a rating curve of known vintage and matching datum. The synthetic check experiment illustrates a different limitation: when a signal is less reliable than the controller assumes, it may encourage decisions that perform worse than making no check at all. This favors reporting misses and false decisions separately and examining how observation quality enters a policy. It does not establish an operational threshold or show that a route should be used or avoided.

A published accounting aggregate can reconcile without supplying a defensible restriction on an individual signed obligation. In Harvey, programme and agency scopes differ, declaration-relative maturity differs, and later recoveries can affect the published prior-year vintage. Tighter interval-comparison bounds follow from using shared outcomes, not from inserting these aggregates as bounds. The fictional endpoints describe the possible contrast on a fixed roster; they do not estimate nominal interval coverage, correct selection of the roster or resolve sampling uncertainty.

The [portable Joplin snapshot check](https://github.com/leonmarienga/ML-thesis/blob/dd26744063fd37c9bb92ab66be068730081a9764/research/prototype/joplin_snapshot_reconciliation/REPORT.md) is a separate companion to the sealed viewer. Across 40 native snapshots per browser replay it confirms the selected archive rows and distinguishes later NWS event endpoints from the issued list. The 17-, 19- and 21-minute differences start at the archived issue time; the checker leaves recipient receipt unverified and personal warning lead undefined. This verifies exported evidence semantics rather than authenticating receipt or measuring participant performance.

### 5.3 Eligibility and objective choice

A record's timestamp, issuer and apparent geographic overlap are not interchangeable with documented availability and compatible measurement support. These distinctions explain why the newest physical evidence strengthens the screening protocol but does not independently validate funding prediction. Similarly, the modeled gain in expected service does not establish better adverse-world coverage. The decision support interface should make the chosen objective and its uncertainty assumptions inspectable. The shared scorer has been verified on fictional plans; no equivalent three-arm participant workflow was evaluated.

### 5.4 What a physical constraint or trigger can establish

A model can satisfy a conservation constraint with respect to its stated budget and still predict poorly if it omits a store or an inflow. Likewise, a reported trigger and district choice cannot certify that an implementing partner had enough time, registration, funds or stock to deliver a service. The three evidence types in Appendix M are complementary diagnostics, not a pooled validation. The prospective participant comparison still requires compatible second-look conditions and session-level assignment, not repeated packet observations counted as independent people.

### 5.5 What same-bed agreement does not establish

A fixed terrain and forcing isolate one controlled configuration, not unmeasured catchment behavior. Similar final levels can coexist with material timing and transient discrepancies. Likewise, a mapped footprint does not show where water was deep and a warning issue is not receipt. The model comparison therefore tests consistency with a reference implementation under declared conditions; real-event transfer and decision eligibility still require different data.

### 5.6 Which dependencies the framework must record

Later maps can incorporate a different representation of the source and more measurements. Replacing an earlier product with a later preferred version would change the decision input, not just update the file name. A synthetic prevalence prior can also reduce variance while worsening overall prediction loss if it adds enough bias. Finally, the expected total number served can remain unchanged while simultaneous access determines who receives enough in each zone. These are separate ways that a summary statistic can hide information needed for a decision. Neither the archive comparison nor the two synthetic fixtures supplies the independent outcomes needed to validate a funding or relief policy.

### 5.7 Admission decisions and objective choice

Matching a place name and timestamp is useful for crosswalking products but cannot resolve a discrepancy in physical quantities or replace provenance. Physical reconstruction and a forecast available before the event should be evaluated separately. In resource decisions, accounting for dependence can favor either redundancy or breadth. The decision-support application should let a reviewer see expected outcomes and floors separately, along with the assumed observation cutoffs, grouping and scenario law. The new diagnostics do not upgrade the funding classifier, establish a transport benefit or measure the effect of human–AI advice.

### 5.8 Verification has different costs and estimands

A request, approval, first publication and actual receipt are different records, even when their dates agree. This distinction also applies to sensor samples and model presentation. Knowing that a plot was shifted after the fact is enough to disqualify that plot as an untouched timing comparator; exact original outputs would be needed to reopen it.

Verification can change either decisions or the quality of their evaluation. Selective reviews discover some cases but do not establish how many were missed. Partial information can improve a policy given the same reserve and still fail to justify waiting, because waiting reduces in-horizon service. In a decision display, report the comparison with immediate action, the population and verification scheme behind any recall bound, and the assumed dependence rather than showing an undifferentiated improvement score.

### 5.9 A useful prior is not a transportable result

Forecast availability and observation support are separate requirements: an exact archive key cannot establish either dissemination or that a sampled field represents an event maximum. Likewise, a conserved synthetic process can give a useful prior under one generating law and still increase error under a changed loss or routing law. A simpler physics calibration can outperform a more flexible correction even when the correction beats a direct baseline. These checks argue for independent, prespecified comparisons, not for extrapolating the simulated gain. Separate stock paths and a common scorer reduce software ambiguity, but do not remove the need for institutional clearance, an independently run comparator and a matched review opportunity in a prospective study.

### 5.10 Limits of what a subset, a curve or a single score can tell us

Document authenticity does not by itself establish the use of a variable at a decision cutoff. An observed regional river-stage rise is not a bridge-level forecast verification point; and numerical ranges from a different target, revision or datum cannot narrow the analysis. A licensed or formally requested archive, if later obtained, still needs a station crosswalk, comparable native rows and explicit observation and receipt clocks.

Selection objectives must remain visible in the prototype. Holding the same marginal probabilities does not preserve joint shortage, minimizing worst-case absolute unmet units is not minimizing regret, and equal total shortage can conceal very different service by zone. For funding, proposed data acquisition can prioritize influential *missing records* on the fixed roster, not selectively reframe the analysis or promote a candidate. For human comparison, completion bounds do not authorize reconstruction of withdrawn scores or relax institutional approval. The directional rehearsal is not a weak-null test or a two-sided extension.

### 5.11 Guard against changing the geographic or humanitarian question

An alignment based on storm date, a plausible track, and a shared calendar cutoff can silently replace a published office segment with a later cross-office measurement. Documentary availability and comparable support are different admission checks. Likewise, lower average reconstruction error can coexist with greater error at peak intensity when the synthetic generator misses a plausible anomaly. An appropriate transfer screen therefore preserves plain interpolation and measures both peak and spatial error under held shape shifts. In logistics, the same total quantity can favor different plans depending on documented per-zone minima. Show the relevant decision maker the zone trade-off, not a single nominal service claim.

### 5.12 Separate failure mechanisms from route geometry and implementation readiness

A primary corridor and its nominal alternate can fail within the same event; designated detour status does not prove arrival. A useful route comparison therefore records most recent authenticated constraints for the specific vehicle, reports how joint failure changes with dependence assumptions, and identifies any trade between average aid, simultaneous service and preventing complete failure. Where observations exclude a bridge or records provide only an advisory vintage, show the evidence gap rather than a dry, open or timely-arrival label.

The Garyllis and Iowa studies illustrate why a hazard-to-route workflow is not itself a novel contribution (Kountouri et al., 2026; Alabbad et al., 2024). Shelter suitability and network reachability are different from the quantity of supplies delivered by a deadline. The distinct contribution here is a comparison of finite-stock policies that records what route information was available, who was eligible to travel, and what service each simulated plan completed. A field comparison would need dated direction- and vehicle-specific access records, linked to departures, arrivals and receipts in independently held episodes. Neither modeled flood exposure nor the existence of a selected corridor supplies that evidence.

The separate [two-truck sequencing experiment](https://github.com/leonmarienga/ML-thesis/blob/394a7cdd6f55d4014061fd5e09263f508ebf63c2/research/logistics/route_sequence_deadlines/REPORT.md) illustrates the difference. With the same eight crates and two trucks, the nominal flexible route raises the least-served-zone coverage from 50% to 75% and saves five travel ticks, but delivers one fewer crate to the designated high-vulnerability zone. Under a held closure at the A-to-B departure, it completes no deliveries to B. Under a blocked return from B, completed on-time B deliveries still count. The result depends on the fictional network, deadlines and specified disruptions. It neither validates a real route nor establishes an overall advantage for flexible routing.

In the [single-turn recourse extension](https://github.com/leonmarienga/ML-thesis/blob/54abb5d3a8719512cff90ee6303a0a01426ad670/research/logistics/route_report_recourse/REPORT.md), the same trucks retain their eight-crate manifests. Truck 1 chooses the direct road or a detour at the end of unloading at A, using only a closure report received by that moment; truck 2 is unchanged. Paired comparison against the direct road across 60 deliberately crossed scenarios restores timely service to B in two cases, ties in 45 and loses it in 13. The nominal detour unloads at B exactly by its deadline, so a single tick of delay makes it too late. Substituting report issue for receipt changes six route choices and alters on-time service in three scenarios, in both directions. These counts are conditional on the constructed scenarios, not probabilities, field observations or support for dispatching on that rule.

A funding episode graph is an admission control, not evidence of additional outcomes. An unresolved link can connect the fit and held sets through a declaration that is not scored. Conservative quarantine protects the proposed split but can reduce the independent sample size. For the tabletop, in-process parity and replay are necessary software checks, not a substitute for approved recruitment, server-side assignment and clocks, transactional submissions, or a matched study design that tests whether advice improves decisions.

The same extra evidence may be decisive for one objective and irrelevant to another. Show whether an approval depends on total service, least-zone service, or a verified cutoff; do not turn an interval narrowing into a policy win. A late receipt can change retrospective certainty without changing what was knowable at dispatch. Likewise, equal forecast end times or agreed horizontal coordinates do not certify a common verification window or vertical datum.

### 5.13 Protect the timing, denominator and unit of each decision

A close hydrological peak need not imply a useful warning. The warning horizon, travel-time uncertainty, historical product issuance, actual receipt, a compatible gauge datum and matched positive observations are different requirements. The all-negative stage pilot cannot validate warning sensitivity. Independent positive and negative forecast cases should be selected under a locked chronology before comparing crossing time or using model outputs as operational inputs.

The Nashville comparison shows that the same site can provide a selected positive example and a fixed quarter with no sampled exceedance. Missing slots prevent a continuous absence claim, and ten advisory editions are not ten independent events. An advisory without a sampled crossing is not a warning false alarm. Neither cohort establishes operational warning sensitivity or specificity. The Stawamus mismatch is not a forecast error: the bulletin describes current conditions and the observation's identity is unresolved. The [offline evidence comparator](https://github.com/leonmarienga/ML-thesis/blob/251b9d007d7aaae4aae68a765e0e2156696a9210/research/prototype/evidence_comparator/REPORT.md), built separately from the sealed package, illustrates how an authored timestamp can be shown without treating it as receipt or generating a recommendation.

Likewise, preserving minimum coverage is not the same as preserving current delivery. If a route is closed, the all-need minimum may be zero for all options; a policy may withhold stock from a reachable zone without lowering that measure. A meaningful allocation review must show that tradeoff, test explicit immediate-volume protection and state what is known about future route access before committing stock. The scripted comparison establishes no human effect. A real comparison requires institutional approval, matched information and time, and independent execution of the three arms.

An audit trail or reported state contribution is not a federal signed Mission Assignment posting. Historical name aliases and uncertainty about billed or closed amounts must remain explicit rather than be turned into zeros or proxy labels. These additions narrow the claims of the framework without changing the frozen historical reconstruction or lifting the holdout embargo.

The controls illustrate distinct reasons to abstain. Denser sampling can narrow the time interval of a recorded crossing without resolving gaps or establishing the timing of a public warning. A surveyed elevation can corroborate a vertical reference without converting a qualified reading into a clean time-series outcome. Likewise, protecting zones conditional on a missing request is not the same as improving the worst expected performance across all requests. If protecting that group is an ethical requirement, specify it separately and report the resulting change in total service and coverage elsewhere.

### 5.14 What the archive and the reviewer workflow validate

A rainfall archive can support an aligned comparison without establishing what was available to a responder. The Ahero contrast reverses when the reference changes; neither reference can authenticate local gauge rainfall or bridge passability. Likewise, the FEMA audit distinguishes amended authority, performer obligations, and reimbursements without recovering a certified declaration total. Keep the catastrophic funding test closed to substitutes even when several official sources agree on a rounded amount.

The observed browser, receipt, and rollback behavior applies to the scripted fixture on a local machine. It does not establish browser or proxy cache behavior in a deployment, trusted production enrollment or clock handling, independent AI advice effectiveness, or any human effect. Keep no-score timeouts separate from infeasible zero scores in a future study, preserve assignment and decision clocks in the audit trail, and obtain approval before enrolling participants.

### 5.15 Evidence requirements for guarantees and fallbacks

A sensor's error rates can remain stable while the residual distribution within its predicted groups changes because the underlying mix of severe events changes. In the fictional experiment, stratifying by a noisy proxy retains smaller intervals on average than pooling but does not protect the severe subgroup. An operational display should separately report which intervals were withheld, which were issued with weak support or fallback, and how coverage is measured. No numerical assurance should carry across deployment regimes without validation.

A similar distinction applies to resource decisions. Counting units across incompatible commodities can conceal a bottleneck even when the stock and demand totals balance and every route is passable. Confirm the commodity mix if it could change the dispatch, and report the conditional service guarantee if it cannot be confirmed. An intervention based on a date match or a local audit ordinal faces a different problem: before attributing that result to a historical decision, first establish the observation version, receipt, or transaction identity that the decision actually used.

### 5.16 Fewer assumptions are preferable to false precision

A second reading can narrow a runoff interval without correcting a drifting instrument or the wrong response mechanism. The nonempty but incorrect intervals in Table T25 are especially important: testing feasibility is necessary but does not establish that the process lies within the assumed family. Establish forcing, drift and rate bounds independently before using them for decisions. Conversely, improving a nominal synthetic condition is not a reason to disregard the failed regimes.

Evidence admitted to a review lane does not become a predictive label. The distinction is financial as well as physical: a closed assignment can have been used in full or reduced, just as a later archived hazard value can be accurate without having been available at a prior cutoff. Separate issuance and conditional coverage from end-to-end coverage, and compare advice agreement with service outcomes under a fair design rather than using it as a proxy for benefit.

### 5.17 When retrospective corrections and planning ties change the verdict

The Sandy replacement was issued after its stated performance interval. The later record can clarify which work was ultimately authorized, but the model must not use that clarification to reconstruct earlier knowledge. At Whitesburg, the reported pre-destruction increase implies a conditional lower bound of 20.7 ft and no upper bound. As a result, the illustrative 21.5-ft threshold remains unresolved from that evidence alone. Its unresolved status is material: turning it into a negative would silently change what the evaluation measures.

A common hidden peak can support a bounded model comparison without becoming an observed training target. Report the missingness mechanism, the bound assumptions and the proportion of unresolved comparisons. The constructed shelf-life example shows a related risk: equally optimal plans can respond differently to a delay outside the planning states. Check simple controls and record the tie rule before stress testing. In the present design, the near-first rule still fell below its modeled minimum in 54 of 64 longer-delay cells. Its relative advantage does not justify dispatch guidance.

### 5.18 What the comparator must keep fixed

The wildfire example shows why a validation report should pair footprint overlap with area error and change-specific diagnostics. High intersection-over-union need not translate into useful prediction of newly mapped areas. Conversely, the bulletin date error does not become a geometry error merely because both sources describe one fire. A credible follow-up needs disjoint episodes, acquisition windows defined before scoring, and a separate receipt check before making decision-time claims.

In allocation, optimizing the expected service level leaves a genuine choice when several assignments tie. The expiry-margin tie-break provides one controlled example of why to preserve both the objective and the selected plan. Displaying only aggregate receipts hides which zones are vulnerable; field assessment must identify geographic outcomes, realistic handling and delay costs.

For the human comparison, an unaided final submitted after earlier advice exposure belongs to an exposed trajectory even if advice was unavailable on that particular screen. An equal second-look interval, blocked parallel randomization and common scoring are the preferred comparison conditions. A crossover's first period can address an unexposed first-task contrast, while later periods need a separate stated interpretation. Real participants, recruitment, data retention and any deployment remain subject to institutional approval.

### 5.19 When an archive changes the question

The published NIROPS dataset describes an on-request, prioritized acquisition process (Magstadt et al., 2026). The fictional wildfire fixture demonstrates why that fact matters for evaluation: a rank reversal can occur from selecting which outcomes are present even at a common horizon. A second reversal can occur when the target shifts to the next observed perimeter, without removing a starting case. Recovering the complete synthetic 24-hour scores with known probabilities is an algebraic check; the real observation probabilities are not supplied by either archive. Accordingly, an authentic analysis should publish the match rate along with paired errors, stratified by lead time and incident.

Dadia exposes a distinct gate: an independently read source table can fail even though a PDF and vector match numerically. Borrowing a source ID from a later edition would attach a different date to that polygon. Treat the unmatched transition as unscored rather than interpolating a source date. A retrospective grouping of archive observations must not become a claim about which forecasts a responder could make at the time.

The Irma audit has a parallel implication for the funding track. The presence of a verifiable dollar value does not establish the signed target or comparable declaration scope. The research software can display documentary evidence and abstain from target assignment. The frozen historical benchmark remains an auditable reconstruction; these new records do not confirm a better funding predictor.

### 5.20 Independent evidence and stable claims

A stable source link and a stable conclusion are different achievements. Rhodes supplies a case in which image linkage succeeds but decision-time comparison still fails. PAGER supplies the reverse caution for derived quantities: authentic successive publications can differ substantially, and the changed exposure estimate cannot be attributed to better shaking prediction until their common map support, population layers and independent measurements are checked. The signed financial endpoint imposes a further constraint: arithmetic agreement establishes the report's total, not the target the model should predict.

Changes to the assumed dependence can affect an evaluation without changing its selected action. With both demand and route marginals held fixed, the synthetic allocation plan stays optimal as expected service varies by 25 percentage points. Its state-level service can still be worse than that of a tied plan. For prospective work, report state-level tail service alongside expected coverage, use fixed scenario strata, and say whether each result applies only to those named scenarios. In the runoff example, assuming the wrong physical release rates defeats a sensor adjustment that succeeds when the rates are right. These comparisons support checks for misspecification, not a claim that a more elaborate policy or interval always wins.

### 5.21 Distinguish absent features from unresolved outcomes

An as-known mission count may add legitimate predictive information, even without using dollar fields. That claim depends on more than removing amounts from the input. If approval, reporting or collection changes, an observed-count model can lose accuracy without any change to underlying mission counts. Test that mechanism with the coverage-only control and a fixed fallback rather than attributing the gain to severity or need. The Ian and Helene audits locate different gates: time can change which version is visible, and a visible aggregate would still not identify declaration-linked root counts.

Outcome maturity creates a separate problem. Even a fully eligible alert roster cannot establish recall merely by checking those whose ledgers are complete. Report unresolved cases by alert status, show feasible full-cohort bounds where the roster permits them, and distinguish those bounds from sampling uncertainty. Independent verification of some nonalerts is essential for interpreting rare-event recall when full verification is infeasible. Neither documentary example is an independent funding test, and neither fictional example justifies promoting a model.

### 5.22 Preserve the unit of assessment when results leave the model

A single rain gauge cannot resolve the location of rainfall within a watershed. The Ellicott City contrast shows why the archived spatial footprint and reach-level timing should be checked before attempting to infer localized severity from a mainstem peak or a storm total. The connectivity fixture complements that warning with a distinct result: improving a probability score does not ensure better alerts at a fixed cutoff. A credible field study should evaluate probability accuracy and decision costs separately on independently chosen episodes with known observation support.

An analogous problem arises in relief allocation. Grouped fill combines sites with different demands and masks how supplies are distributed within each group. A district optimum may therefore admit sharply different outcomes for the least-served site. The preferred reporting practice is to present both scales and include the original demand and stock assumptions with any exported analysis. A site floor can protect service where its denominator is credible, but its feasibility and trade-off must be checked rather than assumed. Agreement between the browser and the replay confirms implementation for the tested examples; it does not establish actual delivery.

The completed-response comparison addresses a narrower set of scenarios than the assigned-arm comparison. In the fictional exercise, learning the pooled total of the two missing scores would settle the assigned-arm order while leaving the uptake association unresolved. Recovering scenario-level finals is valuable; if they cannot be recovered, show the compatible ranges and state which denominator each contrast uses. Keep a confirmed no-action decision distinct from an unobserved result, and do not claim that accepting advice caused improvement. Approval and an appropriate consent process remain necessary before collecting participant results.

### 5.23 Check whether the comparison survives changes in evidence support

Agreement on a historical total does not supply the signed actions or cutoff needed for model validation. The Katrina reconstruction can serve as an archival cross-check by declaration, while the retrospective DRF total is inadmissible as a substitute for the narrower Mission Assignment target. In a rare-event comparison, verification of enough cases to establish the population of interest is part of the evaluation. If final net obligations are unresolved, the sign of a mature-only contrast can reverse on the eventual catastrophic roster. A certified bound can resolve one estimand before it resolves another; tail and whole-roster claims therefore need separate criteria.

Observations of warning issuance can support case-specific documentary timing, but not the time an individual could act. Use episode and spatial identities rather than matching place names alone. For the software, replayable exports make the geographic denominators visible and the separate tabletop trajectories make stock carryover visible. A one-step lead does not determine which policy serves the later packets. A prospective study should fix how the episode-wide utility weights early and late service, along with how unscored finals are handled. Keep the claimed scope at the tested fictional conditions until independent field or approved human evidence is available.

### 5.24 An apparent match can conceal different transactions, outcomes or processes

Evidence quality depends on what the record identifies. Deduplication in the Katrina exhibits moves the partial sum across a monetary boundary, showing why a historical source can appear to support a catastrophic label despite lacking the required final ledger. The USAID and FEMA agreement on shipment count adds descriptive context; it cannot be counted as independent destination confirmation. Distribution, reimbursement and signed FEMA obligations require separate outcomes.

The peak experiment shows that improving instrument range alone will not distinguish candidate physical curves if the extra observation still sits where the curves agree. Given an omitted mechanism, a wide envelope can fail to contain the outcome; a later model rejection does not retroactively establish coverage. The three-arm software experiment likewise validates state accounting, not the efficacy of advice. A prospective study must establish trusted assignment, disclose advice only at the specified phase, and validate both the interface and durable state before evaluating participants.

### 5.25 Initial state and measurement support limit transfer

The dry and prewetted cases in the synthetic experiment cannot be distinguished from probe rainfall and initial sampled runoff alone. The result narrows the required design of a field test: the initial-state evidence must contain information beyond the new storm and must be available before use. Antecedent precipitation can be a practical proxy, but it is not measured soil moisture, and a point moisture observation does not directly identify a catchment-scale drying parameter. The Lucky Hills geometry audit helps locate candidate instruments; it cannot validate the synthetic parameter settings or establish disaster-scale skill.

The archive, simulation and reviewer replay expose different risks in apparently comparable quantities. An hourly peak can omit a valid higher sample; a fiscal-year split can put two records from the same physical event on opposite sides of a test; and an aggregate service gain can coexist with no gain in minimum coverage. Review decisions must preserve the time grid and quality flags, the episode grouping and the full service denominator. None of these checks substitutes for field validation or a participant comparison.

These results explain the purpose of retaining bands: a useful $500M warning is a different decision from distinguishing two relatively small obligations. They also show why the bands alone do not solve the rare-event problem. With one and three held cases in the two highest bands, independent dollar specialists cannot be justified by the pooled 81.91% result. Retain six bands for reporting and auditing, compare a direct large-obligation screen under a fixed review budget, and allow partial pooling or a fallback for sparse dollar strata. The [clean historical target-blind refit](https://github.com/leonmarienga/ML-thesis/blob/4b03303fdfd6a4bba8334b1af31d80d4e0fcc215/research/funding_rl/target_blind_clean_rebuild/REPORT.md) reproduced the earlier candidate's predictions but did not change its no-promotion decision.

### 5.26 What the additional evidence justifies

The financial-source audit explains why newly located catastrophe documents do not automatically enlarge the validation sample. A complete transaction history, an aligned measurement horizon, and an independent episode are separate conditions. The Sandy forms improve the evidence for a particular dated action without establishing a new, comparable funding outcome. This preserves the difference between FEMA obligations, assessed economic harm, and unmet humanitarian need.

The physical and logistics studies expose different measurement gaps. The Washita comparison establishes retrospective discharge support; clock compatibility on one day does not establish a synchronized rainfall–runoff benchmark. The Migori documentary case shows why a displayed repair update should not alter an authority notice state or assert that a vehicle can cross. The interface should label the authority action separately from subsequent reports and show unknown physical access rather than silently imputing open or closed.

The runoff results show how better-constrained uncertainty within an assumed model can coexist with error from choosing the wrong model. An added observation reduced width in the supported case. Under excessive bias it rejected many cases but generated two incorrect conclusive calls. In addition, an envelope can admit numbers that none of the candidate mechanisms supports. These findings motivate retaining disagreement and infeasibility in the research interface. They provide no basis for narrowing the field uncertainty intervals, promoting a funding estimator, or treating a simulated threshold as an operational recommendation.

### 5.27 Report the constraint that determines the comparison

A system can improve the decisions it completes while leaving more assigned cases unserved. That is why the timed comparison keeps completed-case quality separate from total timely service. The prototype and a prospective study should record when a draft became usable, when advice was available and when a final was committed. If a usable draft is retained after timeout, it is a completed fallback rather than a missing response. There is no empirical basis here for selecting a real wait cap or for extrapolating the scripted exercise to field conditions.

Pairing on shared demand does not license forcing the same realized post-action outcomes. If an early dispatch changes later demand, each policy needs its own state transitions under the same exogenous scenario. Likewise, cellwise agreement does not establish a joint flood footprint when the error can be shared. The [USGS Vermont comparison](https://github.com/leonmarienga/ML-thesis/blob/67756f212841db2ec956944e18f500e98e89be9f/research/physical/vermont_mark_support/REPORT.md) illustrates a separate issue: nine of 15 site-pair ranks among six published indirect peaks changed when discharge was divided by drainage area. Neither ranking measures damage or humanitarian need. The published mark comparison is retrospective, and the original survey tables were not available for this revision.


### 5.28 State which decision the score can support

A case can rank high enough to review, be assigned the wrong exact band, and still have a poor dollar estimate. The real-only screen in the archived comparison reached every observed case above each upper threshold at 40 reviews, despite zero exact Band 5 or 6 hits. Conversely, in the *prior forward-adapted specialist anchor*, giving the amount model the held true class reduced the MAE from USD 32.179M to USD 12.063M, leaving substantial error even under oracle routing. It does not establish the performance of the newest candidate or characterize errors in each tail band. The result identifies both an historical routing bottleneck and residual amount error, not a usable oracle. [Anchor and estimator distinctions](https://github.com/leonmarienga/ML-thesis/blob/166be0f10f56c12981bcf0521e8a7f34247aff12/research/manuscript_hydrology/funding_review_locator/REVIEW.md).

The same separation matters for logistics. During Cyclone Idai, the dated N6 announcement included heavy trucks; a different corridor carried reported 15 and 30 tonne classes with different difficulty. The 48-hour readiness rule and the 24-hour service request update do not share an authenticated endpoint or effective supersession. Neither an open corridor nor paperwork proves travel or signed consignee receipt. The [tested offline inspector](https://github.com/leonmarienga/ML-thesis/blob/cd06e22b3ea00ee9b113e78dd00c956219c80474/research/prototype/idai_evidence_inspector/REPORT.md) keeps those claims separate and is not a field trial. Similarly the Nyando chart labelled Muhoroni has no verified match to either the Ogilo or Ahero Bridge gauge and cannot supply a bridge lead-time result. [Nyando evidence crosswalk](https://github.com/leonmarienga/ML-thesis/blob/1ef5be70dec1082ef02018012c0353086211433d/research/authentic/ahero_sampling_support/rain_archive/ROAD_EVIDENCE_CLOCKS.md).

### 5.29 The evidence cost of validation is not the cost of producing a score

Under a fixed-sample, independent Bernoulli design, even perfect recovery would need at least 14 eligible positives out of 14 to reject recall at or below 80% at one-sided 5%. In an illustrative design where true recall is 90%, the first sample size attaining 80% power is 82 independent positive episodes for one claim. If separate success claims can be made about either upper band and a 2.5% error budget is used for each, the corresponding sample is 107 per band. These are planning assumptions rather than properties of the trained models. Neither synthetic positives nor repeated views of the same disaster fill those slots. [Design and assumptions](https://github.com/leonmarienga/ML-thesis/blob/c746191f71e234fecd2491dad853cd2ccd44bc5a/research/funding_rl/tail_confirmation_design/REPORT.md).

The archived river experiment illustrates the parallel distinction between accuracy on repeated time samples and transfer to a new flood. The apparent longer-lead improvement warrants a fixed test on independent episodes with authenticated receipt times and strong downstream-only controls. It does not validate an operational hydrograph, a route closure threshold, or a humanitarian outcome.

### 5.30 Preserve what aggregation removes

An exact comparison can still answer the wrong question. Calibrating a physical model against hourly means can validate average flow without validating its peak; both model and measurement must be compared on the same temporal support. A district reporting system can likewise confirm total receipt without establishing service in each community; display uncertainty or infeasibility rather than equating a district pass with a community pass. Finally, published cost estimates should not be reconciled into signed obligations by subtraction. In all three cases the framework needs the quantity, geography or time support, evidence stage and verification status alongside the number.

### 5.31 Separate uncertainty about labels from sampling uncertainty

Independent evaluation requires both outcomes and a defensible roster. Complete-case metrics can favor a forecast that does not dominate across attainable label completions. First report the paired fixed-roster range and the assumptions that narrow it; then distinguish that uncertainty from performance variability across independent disasters. Likewise, verify the support of physical measurements before calculating errors and keep district receipt separate from local fulfillment. Greater precision in the interface cannot supply evidence absent from the underlying records.

### 5.32 An alert can reach an episode without identifying its highest-obligation member

The declaration budget holds analyst touches at 40 records by construction, but yielded different numbers of unique episodes. Comparing policies at equal declaration count does not equate the workload of episode-level investigations. Broad episode credit is defensible for a system that links related declarations and opens their context; without prospective evidence of those links, it is only a sensitivity analysis. The larger direct-detection gain should not be reported as two newly reached incidents. [Timing and episode audit](https://github.com/leonmarienga/ML-thesis/blob/733971ac1787e976fd90a49ba5453c868a06e790/research/funding_rl/timing_episode_review/REPORT.md).

The authentic data checks qualify rather than reverse the previous findings. The FCC series is a service-state measure, not a damage census. The Maria analysis distinguishes indicator creation from named agency delivery and public catalogue dating. The fire reconciliation prevents nearby accounting aggregates from overriding a valid historical join. Failure at the Big Dry Creek coverage gate limits generalization of the earlier streamflow finding; it is not evidence of negative model skill. These safeguards reduce the risk of treating better data availability as better decisions. [Puerto Rico communications and delivery audit](https://github.com/leonmarienga/ML-thesis/blob/472f553fc2dae15dc4f5bb6304f6969d46443c12/research/authentic/puerto_rico_comm_dpm/REPORT.md); [California fire accounting audit](https://github.com/leonmarienga/ML-thesis/blob/e8e918d6b23fa075d5f83e864f56d3e974626cfc/research/funding_rl/california_fire_identity/REPORT.md); [Big Dry Creek coverage gate](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md).

### 5.33 Why the observations do not establish a general transfer or escalation mechanism

Llano extends the evidence beyond a single network but was selected using public flood summaries. Quarter-hours, delays and leave-one-day-out comparisons within this event are dependent and cannot represent additional independent storms. Cross-case absolute MAEs do not measure relative difficulty on the same target distribution. Approved archive values and imposed delays demonstrate neither historical receipt nor an operational warning. A defensible extension would predefine a multi-episode sampling frame, include archive failures in the coverage accounting and validate on records with verified receipt before combining physical predictions with logistics decisions. [Llano locked replay](https://github.com/leonmarienga/ML-thesis/blob/315ba2094d95ba0441c4f76d502a467526b17b4a/research/physical/llano18_transfer_gate/RESULTS.md); [Big Dry Creek replay](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md).

Recorded obligations alone cannot distinguish installments, scope expansion, cost-share changes and closeout. In the fictional enumeration, identical underlying amounts produce 36/42 band moves under larger initial observation error versus 12/42 under smaller error; signs balance overall, despite one-way transitions at the outer bins. The fixture is an interpretation check, not a calibrated account of signed FEMA amounts. Agency, attention and planned duration should not be called causes without independently timed workload and decision evidence; meaningful comparisons require exact scope and signed actions. [Maui form audit](https://github.com/leonmarienga/ML-thesis/blob/4a1777f66780d9f80e560de5b52f989bda1cb450/research/funding_rl/mission_installment_admission/REPORT.md); [Fictional transition enumeration](https://github.com/leonmarienga/ML-thesis/blob/1637dbf76ce57bf4a39c78f0589dd185c58dec69/research/synthetic/mission_initial_band_noise/REPORT.md).

### 5.34 Why matching the comparison matters

The funding viewer and the proposed tabletop evaluation have the same methodological risk: a change in which records or tasks get counted can look like a performance gain. Holding review workload fixed answers a different question from comparing the raw alerts produced by each rule. Likewise, balanced assignment in the two human arms would not guarantee balanced observed outcomes if attrition differs by case order or treatment. An eventual study should predeclare the participant-level assignment, report assigned and observed case coverage separately, test advice concealment in the unaided arm, and distinguish quality on a fixed case set from total service under a time limit. Separate AI-only results are descriptive algorithm benchmarks, not an additional randomized group. First-order order balance does not rule out higher-order learning, and neither software test assesses real dispatch effectiveness.

### 5.35 Preserve the scope of an apparent improvement

An audit can strengthen a thesis by excluding a record before scoring rather than returning a precise number for the wrong target. A constraint-defined failure is informative: the gain-matched transfer still failed with some lag and tributary combinations, and a fair allocation did not overcome physical closure. Benefits in minimum coverage may trade off weighted delivery; the criterion encodes a choice, not demonstrated responder preference. For the funding screen, a positive complete-case recall gap can reverse under missing labels even when the alerts were fixed. Report the direction that is supported by admissible completions before discussing generalization. In the Maui records, contractor pricing and initial obligations sit on different clocks and do not identify a price effect for identical tasks.

### 5.36 Match the validation claim to the unit that can change

A newer archive can contain old calibration units, and a specialist can lose its apparent advantage when the sector effect changes. Neither a later date on a data release nor a narrower within-sector error on a stable synthetic regime establishes transfer. A future authentic cost comparison should match requested scope, quantities and financial stage at the decision cutoff. It should choose shrinkage within training only and group shared disaster episodes and procurement vehicles where these compromise independence. The physical comparison needs exact fire and storm identity, observed negatives at compatible rainfall support, and a documented original calibration boundary.

For a future approved human–AI evaluation, freeze the comparison score, optimizer objective, tie-break, presentation and stock reset separately. Log the actual recommendation and final allocation, not just the score. Secondary zone-level differences should be reported without redefining the primary endpoint after viewing results. These rehearsals demonstrate scorer parity under simplified fictional conditions, not the effectiveness of any human, AI or hybrid arm.

### 5.37 Do not mistake a different task for a better policy

When comparing narrower funding bands, collapse the assigned probabilities to a shared parent partition and evaluate unchanged monetary thresholds on the same episodes. Report the within-parent diagnostic alongside, not instead of, end-to-end performance. A fine label can become harder to identify even if a probability estimate improves, and dividing a rare band further can remove useful evaluation support. This exercise does not propose different real cutoffs.

Similarly, an equal count of reviewed declarations does not guarantee equal staff time. A service floor can improve robustness in some route scenarios, but its costs and effects depend on actual deadlines and access. An independently logged completion budget and matched source vintages are required before making operational claims. These are limitations and design requirements, not unreported improvements to the historical benchmark.

### 5.38 Separate evidence gaps from negative model results

The additional audits identify distinct requirements for a future evaluation. Outcome-blind routing is necessary, but earlier fitting labels and prediction-time inputs also need authenticated vintages. The retrospective six-band confusion matrix cannot be rebinned by renaming the upper bands; revised metrics require eligible paired dollar values or an explicitly newly defined predictor. The seven DFA mission bands remain distinct from these declaration-level results.

For hail, an observation is tied to a detector or observer, location and window. A radar pixel or swath and a volunteer report cannot be treated as interchangeable spatial samples. A comparison should preserve the date boundary in the documented reference zone, uncertainty in category sizes, and a pre-specified position and time match. The absence of a volunteer report is not a monitored no-hail observation. Neither case supplies a funding label or an estimate of humanitarian need.

### 5.39 What survives replay is not necessarily what was available

A matching rainfall total can conceal changes that matter to decisions tied to individual hours. The annual table is useful for retrospective physical verification, but it cannot replace archived editions in a decision-time reconstruction. Unmatched hours are not zero rainfall. The direction of revisions in the matched hours is not evidence of a general bias.

Similarly, an exclusion chosen after repeated inspection has not demonstrated lossless screening, even when its inputs appear operationally plausible. Report candidate retention separately from final exact-band recall and preserve the rejected alternatives; this audit introduces no mission-level result. In allocation, distinguish stale intake from a feasible shipment and from receipt at the destination. At the 2-unit handoff setting, the stress-aware total gain comes from the direct destination, not better remote access. Robustness for total delivery therefore cannot be presented as a universal fairness improvement.

### 5.40 Matching scope matters more than a plausible number

The historical funding leads expose different identification failures. Cancellation and reopening can change which instrument the costs belong to; matching an incident narrative does not establish the right declaration key. Reported size alone cannot justify assigning an episode to a catastrophic funding band. Recover an eligible signed action chain at a stated maturity, rather than summing scopes or treating a contractual ceiling as usable data.

Low-flow agreement does not answer how a model behaves where the omitted process activates. Strong source-only performance under a constructed shift is no reason to transfer without authenticated target observations at the relevant support. Likewise, uncertainty is not the same as the value of review. When comparing human-only, AI-only and assisted modes, record actual review burden, nonresponse and changes against an automatic baseline; incomplete source verification and simulated effects should stay visible without obstructing a bounded review release.

## Chapter 6 Conclusion

This thesis presents a reproducible framework for disaster-relief decisions under uncertainty. Its main contribution is not a single model or allocation rule. It is a way to keep historical FEMA obligations, evidence of physical hazards, estimates of humanitarian need, and simulated service outcomes separate while showing how each can inform a decision. The five research questions establish both what the framework can support and where further evidence is needed.

### 6.1 Findings by research question

**RQ1: Obligations and the historical benchmark.** The reproduced frozen Track A router matched the recorded funding band in 830 of 912 historical cases (91.01%), with a $5.015 million mean absolute error for the reported overlay. Four routing rules use actual held-out obligations, so the figure describes a historical reconstruction, not what could have been predicted before the amounts were known. The target-blind alternatives and newly identified archives did not establish an independent forward improvement. A filing locator, a state cost-share estimate and physical damage are not substitutes for comparable signed federal Mission Assignment postings. All 143 reserved FY2025 outcomes remain unopened.

**RQ2: Physical evidence and transfer.** Authentic rainfall, gauge and hazard archives support narrowly defined retrospective checks when station, datum, map edition and spatial and temporal support match. They do not by themselves establish hydraulic response, original receipt or operational forecast skill. Transfer gains did not persist consistently across the evaluated cases; the controlled hydraulic and synthetic studies do not change that conclusion. An unchanged peak can mask a change in short-window threshold status, and the paired stage pilot contained no sampled crossings from which to estimate warning sensitivity. The appropriate next comparison uses independently selected episodes, their original physical-product editions and stronger simple controls, with both pointwise and peak or arrival-time errors reported and explicit source-to-target prevalence assumptions.

The Skagit control demonstrates analytic bracketing at native cadence, not independent forecast validation. The gauge gaps, equipment qualification, and distinction between local stage and surveyed elevation prevent a reliable operational crest or lead-time claim.

**RQ3: Large obligations, uncertainty and screening.** Wider intervals can recover more large cases but are costly in width, and screening results depend on review capacity and whether declarations or episodes count against it. Neither the specialist nor an alternative architecture earned promotion on independently comparable catastrophic outcomes. Declarations linked to the same event must stay together, and any ambiguous cross-split link should be resolved or quarantined. The next validation needs mature signed outcomes with comparable accounting scope, a fixed decision clock, and prespecified review capacity, denominators and missingness rules. Independently check missed cases before interpreting recall. In the static funding task, sampled feedback did not outperform matched full-information controls; that result does not test sequential relief decisions with action-dependent outcomes.

**RQ4: Allocation and logistics.** The simulations expose trade-offs between total service, service to vulnerable zones and the least-served zone. Planned dispatch, receipt and fulfillment remain different outcomes. A reported opening may depend on direction, vehicle class and the notice edition; separate routes can still fail together. Information can help or harm depending on its reliability and cost, so compare it with an immediate-action baseline. A guaranteed minimum requires defensible bounds on unmet need; a simulated minimum-service floor can also leave immediate useful delivery lower. Report expected service, joint failure, immediate deliveries and later service separately. Validate those choices with actual request, stock, dispatch and fulfillment records before recommending field policies.

In the fictional reporting experiment, protecting the no-request group improved its lower bound but reduced the system-wide guarantee. This supports reporting conditional and aggregate objectives separately, not promoting a new dispatch rule.

**RQ5: Prototype and human oversight.** The offline prototype makes evidence provenance, uncertainty and policy choices inspectable. The common scorer and fictional independent AI-only rollout verify software behavior and separate stock trajectories, not how people make decisions. No human-only versus AI-only versus hybrid effect was measured. Any prospective comparison requires institutional approval, independent arm execution, equal decision time and information where appropriate, advice isolation, and fixed handling of missing responses.

The new RQ2 comparison strengthens the case for reporting reference dependence and abstaining when original availability is unresolved. The RQ1 and RQ3 accounting audit admits no additional target; the RQ5 browser and receipt tests advance reproducibility and do not replace the proposed human comparison.

The six bands make the error pattern visible; superiority of six separate estimators has not been established. The defensible claim is historical performance under the stated information set. A decision-time claim needs independently comparable outcomes and predictors whose dates and versions can be verified.

These developments strengthen how the framework reports unresolved evidence, not the model's validated predictive performance. No new independent funding test, catchment transfer result, or human comparison follows from the checks. Future validation should retain paired fixed-workload comparisons, record unresolved labels as unknown, and authenticate observation windows and actual service evidence separately.

### 6.2 Defensible use and next validation

The current package is appropriate for supervisor review as a research artifact, not for automated funding, warnings or dispatch. Three evidence gaps determine the next tests: independent signed obligations for the funding model, decision-time physical records from independent episodes, and observed needs and delivery outcomes for logistics. The framework can already make those gaps visible and reproduce the comparisons made under stated assumptions. Its value is to show decision-makers what the evidence warrants, what depends on their priorities, and where the system must withhold a recommendation.

The additional checks make the next validation requirements more specific. Match the original observation version and receipt before admitting a physical feature. Link each signed financial action before aggregating dollars. For rare outcomes, report finite-bound issuance alongside coverage. For logistics, preserve commodity-specific demand and delivery in the objective rather than interpreting interchangeable units as humanitarian fulfillment. The checks constrain how the research framework can be used; none establishes field effectiveness or justifies lifting the FY2025 outcome embargo.

For a supervisor reviewing this successor, the additional documentation narrows what may safely be concluded: the authentic checks add traceable evidence but not a new signed target, the synthetic checks reveal failure under misspecification, and the software and scripted comparisons do not establish a human or field effect. The historical benchmark and embargo are unchanged. The independent funding, physical and operational validation goals remain open.

The additional financial and physical case audits support preserving the action, measurement and receipt clocks separately. They contribute no new signed funding outcome, and the observed limits of gauge records do not justify replacing uncertain peaks with labels. The fictional evaluations make a different contribution: paired bounds show when ranking is unresolved, and usable-receipt scoring can reveal differences hidden by equal dispatch totals. The next validation should preserve these distinctions when stronger independent records become available.

The later source checks sharpen three boundaries of the framework. A retrospectively measured perimeter can support one-fire persistence benchmarking before it can support a decision-time prediction claim. A logistics tie-break can be evaluated under fixed synthetic objectives without establishing field effectiveness. A scripted tabletop can reject a contaminated comparison design without establishing that real participants benefit from advice. These boundaries preserve the distinction between reproducible research evidence and what a supervisor or decision-maker would still need to see validated.

The revised evidence rules give three concrete checks for the next validation: match an observation to its exact source edition, report failures to match a fixed lead time, and match each financial value to the signed accounting object before banding. The new authentic examples add no valid fixed-horizon wildfire forecast result or new FEMA training target. The synthetic rank reversals identify evaluation failure modes, not a promoted physical or financial model.

The added checks sharpen the next validation sequence. Match the decision-time edition and spatial support before evaluating physical skill, recover signed actions before comparing obligations, and test logistics under plausible joint demand and access states with independently sourced records. If the participant study is approved, decide whether it targets only the chosen exercise cases or a broader scenario population; vary scenarios as well as sessions for the latter. None of these requirements changes the retrospective 91.01% result, opens the 143 reserved FY2025 outcomes or establishes a prospective human, physical or financial improvement.

The day-1, day-7 and day-30 proposal remains a testable next step rather than a validated operating policy. It requires contemporaneously available, declaration-linked mission histories for features and independently comparable mature signed obligations for outcomes. Until those gates pass, retain the metadata control, represent unavailable counts explicitly and treat the new documentation as research evidence rather than a recommendation to forecast dollars or direct aid.

### 6.3 Baselines and evidence requirements for the next evaluation

The findings support three safeguards for subsequent validation. Match localized physical targets to the spatial footprint and time of their evidence. Report both district and least-site service, and preserve the scoring assumptions in exported comparisons. Assess advice using the initially assigned arms, independently run AI-only policies, and an explicit plan for missing finals. The new comparisons neither promote a funding model nor establish effective warnings, geographic fairness in practice, or a participant effect. The verified historical benchmark, the 143-outcome embargo and the separate supervisor-review release remain unchanged.

### 6.4 Next tests following the warning, funding and comparator checks

For monetary validation, acquire independent histories of signed Mission Assignment obligations at the same fixed maturity endpoint and preserve explicit bounds or exclusions if some records cannot be verified. For physical evaluation, connect warning editions and spatial support to prespecified observable impacts and an authenticated decision clock. For allocation and human oversight, retain the replayable service definitions and isolated policy paths, then validate them against independent service evidence or an approved participant protocol. Neither the benchmark, the fixed 20× research candidate, nor the 143-outcome FY2025 embargo has changed. The new work is a source revision and separate software evidence; the sealed supervisor-review package remains unchanged.

### 6.5 Preserve a verified evidence chain before interpreting a predictor or allocation outcome

Require keyed signed histories before adding monetary targets and trip-level receipts before estimating observed delivery. For hazard transfer, collect upper-range reference observations on independent events and compare under realistic uncertainty rather than selecting a physical prior on already examined cases. Connect the tested atomic-save behavior to the authorized research interface before any approved study. These results strengthen the limits and reproducibility of the framework without promoting a funding or hazard model or claiming demonstrated humanitarian effectiveness.

The two documentary audits and the fictional recourse extension point to different information gates. A financial disposition must be tied to a specific action and verified as of the fixed maturity date. A road-status report must be received before the dispatch choice while enough travel and handling time remains. For either application, an apparent early timestamp can refer to an earlier process step rather than evidence usable at the decision. A direct observation or a matched document still does not, on its own, establish final obligations, timely arrival or humanitarian effect.

For new physical forecasting tests, retain raw, time-stamped measurements, document the transformations that create the predictors, and verify both source issue and recipient receipt. Test the shortest useful horizon against persistence on separately selected episodes; report a negative result even when the source provides extensive overlap. Keep inlet-level changes separate from independently observed surface impacts before linking a physical prediction to an allocation decision.

For transfer from synthetic runoff, preserve the forcing history and evaluate peak and recession separately. Proceed to a field test only with independently measured runoff or storage on matched catchments and with the version of every input documented at the chosen decision cutoff. The shared-law fixture supports numerical verification and provides no field model promotion.

Before judging comparative interval coverage, define the episode and its required declarations, fix the forecasts, authenticate which signed outcomes or bounds apply at the chosen maturity, and preserve unresolved cases in the denominator. Report the range of paired differences and sampling uncertainty separately. The present funding evidence and fictional interval exercise do not support promotion of a model.

Two further checks inform the framework without changing the model conclusions: either establish common forecast support and time-valid provenance or withhold the score; and either identify a paired allocation contrast under defensible evidence assumptions or show that the ranking remains uncertain. Neither extension promotes a funding model or replaces prospective participant and field validation.

The antecedent-state experiment adds a separate transfer requirement: compare fixed forecasting methods on independent events using only initial-state evidence available at the declared cutoff, and score held runoff peaks and recession separately. The Lucky Hills geometry identifies a candidate for that test, not an admitted dataset. No result changes the frozen historical funding benchmark, the FY2025 embargo, or the limits on interpreting modeled allocation as humanitarian effectiveness.

### 6.6 Scope after the additional source and prototype checks

The additional studies improve the audit trail for the framework’s inputs and clarify how the prototype should communicate incomplete records and incompatible assumptions. They do not change the validated scope of the framework. The original six-band result remains a frozen retrospective historical benchmark, separate from target-blind prediction. The decision-support evaluations remain conditional on simulation or scripted policies. Independent, equal-maturity funding labels, timed and matched physical observations, and appropriately approved participant evidence are needed for stronger claims. No reserved FY2025 outcome is used.

### 6.7 Reproducibility and the next decision-study gate

The framework can now distinguish a clean launch from a clean single-fold training rehearsal with a tested held-outcome boundary. Full historical retraining, an independent signed funding comparison and prospective physical verification are separate gates. Any approved human–AI study should report both timely service and quality, preserve an unaided second-look comparator and document the scoring policy for unresolved and unserved cases. Shared-scenario contrasts improve interpretation under declared assumptions; they do not establish operational gains. The frozen Track A benchmark and the FY2025 outcome embargo remain unchanged.


### 6.8 Claims retained after the new tail and service tests

Keep all six bands for describing the research problem. Report screening hits and review burden separately from exact-band recall, continuous funding error and upper-limit reliability. The tested feature swaps and upper limits do not qualify for catastrophic prediction. Use the prototype to inspect evidence, show unresolved eligibility and compare simulated policy trade-offs; do not infer a funding commitment, cargo arrival or beneficiary effect. Independent labels with verifiable decision clocks and approved participant evaluation remain distinct future gates. No change is made to the frozen historical benchmark or the FY2025 outcome embargo.

### 6.9 Evidence retained after the episode and source checks

The historical timing evidence supports a narrow, workload-matched sensitivity result: later proxy data reached one additional high-obligation episode under broad credit, not independent proof that operational rare-event recall improved. The source and coverage tests establish what may be compared, not additional predictors or targets. The supported thesis contribution remains a reproducible decision-support research framework with explicit limits on the evidence for funding, physical conditions and humanitarian service. Frozen Track A remains retrospective and outcome-conditioned; the FY2025 outcomes remain sealed. No change to model promotion, field validation or human-study approval follows from this revision. [Timing and episode audit](https://github.com/leonmarienga/ML-thesis/blob/733971ac1787e976fd90a49ba5453c868a06e790/research/funding_rl/timing_episode_review/REPORT.md); [California fire accounting audit](https://github.com/leonmarienga/ML-thesis/blob/e8e918d6b23fa075d5f83e864f56d3e974626cfc/research/funding_rl/california_fire_identity/REPORT.md); [Puerto Rico communications and delivery audit](https://github.com/leonmarienga/ML-thesis/blob/472f553fc2dae15dc4f5bb6304f6969d46443c12/research/authentic/puerto_rico_comm_dpm/REPORT.md); [Big Dry Creek coverage gate](https://github.com/leonmarienga/ML-thesis/blob/d0fe9464fb5de086a97c22ba319d85421f0e9444/research/physical/big_dry_creek_2013_transfer/RESULTS.md).

### 6.10 What is retained from the new physical and assignment checks

Keep the three-hour Llano result as a reproducible, lead-specific archive finding alongside its six-hour losses and the unscored Big Dry Creek case. Keep the mission-source audits as evidence-admission constraints, not new funding labels or measured humanitarian need. None changes the frozen historical Track A interpretation, the FY2025 embargo, the prototype's field-validation status or the requirement for approval before participant research. [Llano locked replay](https://github.com/leonmarienga/ML-thesis/blob/315ba2094d95ba0441c4f76d502a467526b17b4a/research/physical/llano18_transfer_gate/RESULTS.md); [USACE workload audit](https://github.com/leonmarienga/ML-thesis/blob/c72882f713b7f26d3772230f05c46ef60c466ec5/research/authentic/usace_activity_workload/REPORT.md); [Maui form audit](https://github.com/leonmarienga/ML-thesis/blob/4a1777f66780d9f80e560de5b52f989bda1cb450/research/funding_rl/mission_installment_admission/REPORT.md).

### 6.11 Readiness of the comparison and evaluation components

The thesis now documents which scope each verified funding comparison supports and how a fictional common-case register enforces matched exposure. Neither establishes an operational deployment or assistance effect. The next verification gates are browser-level acceptance for the viewer and, before any participant work, approved case content, pinned policy and scorer, reset or trajectory verification, and institutional clearance. The frozen historical Track A and the FY2025 outcome embargo remain unchanged.

### 6.12 Limits retained in the supervisor-review extension

These experiments add reproducible design results and a documented range of failure modes, not newly validated catastrophic funding performance, transfer to new watersheds, or a human–AI treatment effect. Keep the physical, financial and logistics outcomes distinct. The earlier supervisor-review release remains unchanged. Both notebook files passed schema and saved-output checks, but a fresh Jupyter kernel and real-browser acceptance of the new comparison viewer remain open. Any participant evaluation requires institutional and supervisor approval; formal submission requires the university's template and declarations. [Native acceptance record](https://github.com/leonmarienga/ML-thesis/blob/554019b013e2131bd7e8352e82b6c492ca23b4fa/research/manuscript_hydrology/comparison_review_package/NATIVE_ACCEPTANCE_GATE.md). Frozen Track A and all FY2025 reserved outcomes remain untouched.

### 6.13 Claims supported by the additional checks

The added work identifies three conditions for credible continuation: establish independence before scoring a new archive, test whether specialist structure transfers before using it as an advantage, and record the allocation policy separately from the metric used to judge it. The new evidence warrants no change to the frozen benchmark, no promotion of a funding model, no operational claim and no conclusion about participant behavior. The previously sealed supervisor-review edition remains the delivered package; this is an unrendered successor source.

### 6.14 Evidence necessary to argue for improvement

The additional checks clarify when a comparison changes the evidence, the decision budget or the target. None adds independently validated catastrophic funding predictions, real participant evidence or operational relief effectiveness. The sealed review edition remains the version for supervisor discussion; this successor is a source-only research update. The historical benchmark and reserved FY2025 outcomes remain protected.

### 6.15 Evidence needed for the next evaluation

The next funding evaluation requires time-valid fitting targets as well as target-blind prediction inputs and comparable episodes. A physical comparison requires matched observation supports, source clocks and the underlying radar records. The additional audits clarify these requirements without changing the historical benchmark, promoting a model, or replacing the sealed supervisor-review release.

### 6.16 Release and deployment boundary

These checks refine four recommendations: reconstruct records as known at decision time, lock screening before fresh evaluation, count service at receipt within the planning horizon, and name the exact software replay environment. They do not change the frozen retrospective benchmark or the reserved FY2025 embargo. The sealed supervisor-review archive is unchanged. Version-specific browser and native Jupyter acceptance, richer source clocks and fresh comparative episodes remain open; no field or participant effect is established.

### 6.17 What the additional checks change

These checks strengthen the protocol for admitting historical amounts, choosing a release clock, establishing transfer support and comparing capacity-constrained review. They do not change the historical benchmark, best supported model, protected FY2025 outcomes or the delivered review package. A verified source and a defensible conclusion do not require claiming that incomplete sources provide a prediction label or that simulated reviews measure people.

## References

Alabbad, Y., Mount, J., Campbell, A. M., & Demir, I. (2024). A web-based decision support framework for optimizing road network accessibility and emergency facility allocation during flooding. *Urban Informatics, 3*, Article 10. <https://doi.org/10.1007/s44212-024-00040-0>

Balcik, B., & Beamon, B. M. (2008). Facility location in humanitarian relief. *International Journal of Logistics Research and Applications, 11*(2), 101–121. https://doi.org/10.1080/13675560701561789

Barber, R. F., Candès, E. J., Ramdas, A., & Tibshirani, R. J. (2023). Conformal prediction beyond exchangeability. *The Annals of Statistics, 51*(2), 816–845. https://doi.org/10.1214/23-AOS2276

Branco, P., Torgo, L., & Ribeiro, R. P. (2017). SMOGN: A pre-processing approach for imbalanced regression. *Proceedings of Machine Learning Research, 74*, 36–50. https://proceedings.mlr.press/v74/branco17a.html

Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research, 16*, 321–357. https://doi.org/10.1613/jair.953

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). https://doi.org/10.1145/2939672.2939785

Climate Hazards Center. (n.d.). *CHIRPS-GEFS* and *More about Early Estimates*. University of California, Santa Barbara. https://chc.ucsb.edu/data/chirps-gefs and https://chc.ucsb.edu/monitoring/early-estimates/info

Coxon, G., Zheng, Y., Barbedo, R., Cooper, H., Fileni, F., Fowler, H. J., Fry, M., Green, A., Gribbin, T., Harfoot, H., Lewis, E., Neto, G. G. R., Qiu, X., Salwey, S., & Wendt, D. E. (2026). CAMELS-GB v2: Hydrometeorological time series and landscape attributes for 671 catchments in Great Britain. *Earth System Science Data, 18*, 4345–4371. https://doi.org/10.5194/essd-18-4345-2026

Federal Emergency Management Agency. (2024). *Mission Assignments* (FEMA Policy 104-010-3). https://www.fema.gov/sites/default/files/documents/fema_policy-104-010-3_mission-assignments_2024.pdf

GEOGLAM. (2026, April 2). *Crop Monitor for Early Warning, No. 114*. https://www.cropmonitor.org/crop-monitor-for-early-warning-202604

Geurts, P., Ernst, D., & Wehenkel, L. (2006). Extremely randomized trees. *Machine Learning, 63*, 3–42. https://doi.org/10.1007/s10994-006-6226-1

Holguín-Veras, J., Pérez, N., Jaller, M., Van Wassenhove, L. N., & Aros-Vera, F. (2013). On the appropriate objective function for post-disaster humanitarian logistics models. *Journal of Operations Management, 31*(5), 262–280. https://doi.org/10.1016/j.jom.2013.06.002

Huang, M., Smilowitz, K., & Balcik, B. (2012). Models for relief routing: Equity, efficiency and efficacy. *Transportation Research Part E: Logistics and Transportation Review, 48*(1), 2–18. https://doi.org/10.1016/j.tre.2011.05.004

Kountouri, J., Sigourou, S., Pagana, V., Tsouni, A., Kontoes, C., Hadjimitsis, D., & Panagiotou, C. F. (2026). A holistic framework for flood risk assessment and optimal design of mitigation measures. *Environmental Processes, 13*, Article 13. <https://doi.org/10.1007/s40710-026-00818-1>

Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness, J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidjeland, A. K., Ostrovski, G., Petersen, S., Beattie, C., Sadik, A., Antonoglou, I., King, H., Kumaran, D., Wierstra, D., Legg, S., & Hassabis, D. (2015). Human-level control through deep reinforcement learning. *Nature, 518*, 529–533. https://doi.org/10.1038/nature14236

Nguyen, D., Belval, E. J., Wei, Y., Short, K. C., & Calkin, D. E. (2024). Dataset of United States Incident Management Situation Reports from 2007 to 2021. *Scientific Data, 11*, Article 23. https://doi.org/10.1038/s41597-023-02876-8

Peherstorfer, B., Willcox, K., & Gunzburger, M. (2018). Survey of multifidelity methods in uncertainty propagation, inference, and optimization. *SIAM Review, 60*(3), 550–591. https://doi.org/10.1137/16M1082469

Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global surface water and its long-term changes. *Nature, 540*, 418–422. https://doi.org/10.1038/nature20584

Rawls, C. G., & Turnquist, M. A. (2012). Pre-positioning and dynamic delivery planning for short-term response following a natural disaster. *Socio-Economic Planning Sciences, 46*(1), 46–54. https://doi.org/10.1016/j.seps.2011.10.002

Rockafellar, R. T., & Uryasev, S. (2000). Optimization of conditional value-at-risk. *Journal of Risk, 2*(3). https://doi.org/10.21314/JOR.2000.038

Romano, Y., Patterson, E., & Candès, E. J. (2019). Conformalized quantile regression. *Advances in Neural Information Processing Systems, 32*. https://proceedings.neurips.cc/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html

Schnall, A. H., Roth, J., Ellis, B., Seger, K., Davis, M., & Ellis, E. M. (2019). Addressing community needs during the hurricane response and recovery efforts through Community Assessments for Public Health Emergency Response (CASPER): United States Virgin Islands, 2017–2018. *Disaster Medicine and Public Health Preparedness, 13*(1), 53–62. https://doi.org/10.1017/dmp.2019.6

Tellman, B., Sullivan, J. A., Kuhn, C., Kettner, A. J., Doyle, C. S., Brakenridge, G. R., Erickson, T. A., & Slayback, D. A. (2021). Satellite imaging reveals increased proportion of population exposed to floods. *Nature, 596*, 80–86. https://doi.org/10.1038/s41586-021-03695-w

Tibshirani, R. J., Barber, R. F., Candès, E. J., & Ramdas, A. (2019). Conformal prediction under covariate shift. *Advances in Neural Information Processing Systems, 32*. https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html

U.S. Department of Homeland Security, Office of Inspector General. (2006, March). *A performance review of FEMA's disaster management activities in response to Hurricane Katrina* (OIG-06-32). https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf

U.S. Government Accountability Office. (2006). *Disaster relief: Governmentwide framework needed to collect and consolidate information to report on billions in federal funding for the 2005 Gulf Coast hurricanes* (GAO-06-834). https://www.gao.gov/assets/gao-06-834.pdf

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour, 8*, 2293–2303. https://doi.org/10.1038/s41562-024-02024-1

Copernicus Emergency Management Service. (2022). *Wildfire in Dadia National Park: Rapid Mapping activation EMSR605*. <https://mapping.emergency.copernicus.eu/activations/EMSR605/>

Magstadt, S., Wadhwani, R., Whitley, M. A., Martin, T. J., Sitter, E., Wei, Y., & O'Connor, C. D. (2026). A high spatial resolution daily fire perimeter progression dataset for wildfires in the Western United States: 2020–2024. *Scientific Data*. <https://doi.org/10.1038/s41597-026-07695-1>

U.S. Army Corps of Engineers, Jacksonville District. (2017, October 14). *A September to remember*. <https://www.saj.usace.army.mil/Media/News-Releases/Article/1342984/a-september-to-remember/>

U.S. Government Accountability Office. (2018, February 28). *2017 Disaster Contracting: Observations on Federal Contracting for Response and Recovery Efforts* (GAO-18-335). <https://files.gao.gov/reports/GAO-18-335/index.html>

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

Appendix N links to its own verified evidence and scripts. The formatted Process and Implementation review package and its notebooks stop at Appendix M; the new source-only revision does not claim to re-run the full external hydraulic solver or extend that packaged notebook.

The separate archive-reference, accounting-vintage and durable-review checks linked in Sections 3.21 and 4.21 have their own provenance and replay records. They do not extend the four previously executed Appendix S/T/U/V notebooks or retrain the funding models. In the browser proof, the local harness stands in for a server; the static view is not a deployed application.

The separately versioned [post-review evidence notebook](https://github.com/leonmarienga/ML-thesis/blob/faf14447ca11daf68bad80b3f8810c61cf425bbf/research/manuscript_hydrology/evidence_companion_after_t40/REPORT.md) replayed the Charleston and FY2027 archive checks, aggregated the synthetic peak tables, and rescored the saved browser captures using 20 pinned inputs. Two isolated runs produced identical notebook and transcript bytes. This supplement does not rerun SWMM or the browser, obtain new funding labels, or retrain any funding model.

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

## Appendix N Physical verification: terrain, time and observed quantities

### N.1 Controlled hydraulic comparison

Test 1 of the Environment Agency's [benchmark for 2D hydraulic models](https://assets.publishing.service.gov.uk/media/6033a943d3bf7f721f4b0d49/_SC120002_Benchmarking_2D_hydraulic_models_Report.pdf#page=28) supplies a flat-width domain in which the rising western boundary first fills and then disconnects a pond. A memoryless map made solely from the current boundary stage cannot retain the pond when the boundary returns to 9.7 m. The [reduced local-inertial strip](https://github.com/leonmarienga/ML-thesis/blob/ce0ef6e0cca197f51104a5d73b1c49b458362557/research/synthetic/ea_test1_dynamic/REPORT.md) advances water storage and exchange explicitly. Its symmetric reduction uses the identical lateral transects of that constructed terrain; it is not a two-dimensional field simulator.

The locked comparison uses the reduced 10 m, 0.5 s run and a [published full-shallow-water LISFLOOD-FP 8.3 FV1 run](https://scott-jeffers.github.io/benchmark1d2d/tests/A2C-EA1.html). The [provenance and comparison record](https://github.com/leonmarienga/ML-thesis/blob/e4be4bf45f1909521aea2c1b4445c5a237863cde/research/synthetic/ea_test1_comparator/REPORT.md) verifies all 700 effective bed values, west forcing knots, nominal probe coordinates and all 2,402 native minute/probe pairs. Coordinates on exact cell boundaries are ambiguous until a cell rule is defined. The public visualization used the western adjacent cells, while the native FV1 probes and the reduced run used the eastern cells. The native series, not the display plot, is the comparator.

**Table N1.** Exact-minute level differences between the reduced and independently published FV1 runs on the constructed EA Test 1 bed. Wet means saved depth at least 1 mm.

| Probe | First wet saved minute, reduced / FV1 | Joint-wet minutes | Level MAE (mm) | Largest level difference (mm), minute | Final reduced minus FV1 (mm) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 400 m | 65 / 62 | 1,136 | 6.26 | 37.54, 167 | +4.70 |
| 600 m | 107 / 99 | 1,094 | 6.43 | 41.93, 108 | +4.70 |

Both implementations retain water in the isolated pond, but endpoint agreement conceals differences during filling. First wet here means first saved minute above the common reporting threshold, not the exact physical arrival instant. The original reduced-model timing used a different reporting threshold and is not interchangeable. Neither code is ground truth; the two probes are within one test. These discrepancies cannot be assigned to a single numerical difference because the solvers differ in both equations and discretization. The comparison does not identify convergence, uncertainty in flood depths, physical transfer or field skill.

### N.2 Carlisle warning records and observed footprint

Three sources describe different parts of one event: Sheepmount precipitation and discharge, issued warnings for named areas, and the archive footprint of flooding. The [native warning-ledger check](https://github.com/leonmarienga/ML-thesis/blob/4823cd1264f2387d1d664bcacfaa58090c75ccf6/research/followup_20261128/desmond_warning_clock/REPORT.md) found both severe issues at 17:34:38 UK winter civil time (UTC). Relative to the joint investigation's *printed minute labels* for local threshold crossings, the nominal differences were 10 min 22 s in Rickerby and 6 h 40 min 22 s in the city area. The subtraction treats the printed minutes as zero seconds; it is not a measurement of the crossing second, public release or individual warning receipt. The city record reports 2,488 successful contact endpoints of 3,421 across 1,887 registered customers. Endpoints are not unique people, and these counts do not identify recipients' actions. Two source descriptions of the Sheepmount peak also differ in height and time; neither is one of the warning areas' threshold observations.

The Environment Agency [survey-tagged Carlisle outline](https://github.com/leonmarienga/ML-thesis/blob/eead3380b4070affc5b0f068523de8f1959c3546/research/followup_20261128/carlisle_flood_outline/REPORT.md) records a polygonal event footprint of about 14.20 km², not water depth or the sequence of wetting and drying. The verified area covers the whole feature, not just the discovery box. Areas outside it are not established dry negatives; the geometry does not show road passability, damage or assistance received. These three sources increase coverage of Desmond without adding another independent disaster to a test set.

### N.3 A rejected rainfall and discharge pairing

The [Beryl and Mad River verification](https://github.com/leonmarienga/ML-thesis/blob/79ba34d4b754660206c6aece8a4a57bdf2414639/research/followup_20261128/beryl_native/REPORT.md) matched the native HRRR cumulative windows and the Stage IV analysis to 10 July 2024 12:00 UTC through 11 July 12:00 UTC. The USGS series had 72/72 retrospectively approved, unqualified top-hour anchors. The Stage IV header's missing-statistical-input field contained 255 rather than zero, so the frozen completeness rule was not met. That field does not count missing map cells, and its interpretation in this product was not confirmed. No rainfall value was used for a forecast comparison, and no rain-to-runoff model was evaluated. The archive also does not establish when forecasters or decision-makers first had access. The record is kept as a documented exclusion rather than broadening the rule after admission failed.

## Appendix O Map vintages, rare-event priors and joint route access

### O.1 Same product, two archived editions

For Ridgecrest, the US-source product code `ci38457511` v1 and v5 were selected using locked archive-update cutoffs. They were archived about 5.5 minutes and 11.94 hours after the catalog origin. The grids have different extents and 211,140 versus 367,037 nodes. At four prespecified shared locations the later-minus-earlier intensity differences are −0.22, −0.72, −0.90 and +0.02; corresponding peak acceleration changes are −4.20, −1.03, −1.02 and +0.78 percentage points of gravitational acceleration. Signs agree with the nearest-node check. Point versus non-point source, archived station count, and grid extent also differ, so the changes cannot be attributed to any one input. The products are modeled grids, not independent point measurements or verified warning receipt. [Pinned selection and interpolation record](https://github.com/leonmarienga/ML-thesis/blob/72cb56e00a211a75f37044be50e7f332842ef971/research/followup_20261128/ridgecrest_grid_vintages/REPORT.md).

### O.2 Borrowing from a fictional event-rate prior

Training counts are binomial and the next fictional outcome is independent at the same true target rate. Brier expectation is irreducible Bernoulli variance plus the variance and squared bias of the fitted probability. The source prior is centered at 5%; bounded borrowing adds at most five equivalent prior observations to the weak reference. At a true 0.5% rate and 60 target episodes, fixed and bounded borrowing increase expected Brier loss by about 0.000208 and 0.000041, respectively. The bounded rule gives up some benefit under a matched source. These results are neither a recommended cap for real-data learning nor an estimate of a FEMA rate. [Locked design and independent verifier](https://github.com/leonmarienga/ML-thesis/blob/430ae592ebb351b027992a2250cdad9c14b37634/research/synthetic/rare_prior_transfer/REPORT.md).

### O.3 Same route marginals, different simultaneous access

Fictional dispatch plans are selected before either route is observed. Two zones each require ten units, with ten stock units available; protected shipments cost twice as much as contingent shipments and are assumed to arrive. If marginal opening probabilities are p and r, the joint opening probability q is bounded by max(0,p+r−1) and min(p,r). A fixed plan's expected score is linear in q, so its worst expected score occurs at an endpoint. Expected total service does not depend on q in this fixture.

**Table O1.** Expected least-zone coverage (%) at the lower joint opening probability, the independent value, and the upper joint opening probability, for fixed route marginals.

| Marginal open probabilities | Plan selected under independence: lower / independent / upper | Plan selected under ambiguity: lower / independent / upper |
| --- | ---: | ---: |
| 60%, 60% | 22.0 / 23.6 / 26.0 | 22.0 / 23.6 / 26.0 |
| 72%, 72% | 22.0 / 25.92 / 36.0 | 24.4 / 25.184 / 27.2 |
| 80%, 80% | 30.0 / 32.0 / 40.0 | 30.0 / 32.0 / 40.0 |
| 80%, 60% | 24.0 / 25.6 / 28.0 | 24.0 / 25.6 / 28.0 |

In the 72%/72% case, choosing the protected plan raises worst expected minimum coverage by 2.4 percentage points but lowers mean total service by 8.8 points at any coupling. Its worst realized minimum is 20%, and both zones can no longer reach half their stated need. The all-contingent plan reaches that threshold jointly with 44–72% probability across the tested bounds. A robust objective is meaningful only in relation to the service criteria and the assumed ambiguity set. [Exact dispatch and joint-law comparison](https://github.com/leonmarienga/ML-thesis/blob/96db84bff3f642eee52efbfea56a720f00f4e6ef/research/synthetic/route_dependence/REPORT.md).

## Appendix P Decision units and admission

### P.1 Physical quantity and clock (RQ2)

The [Midland bulletin](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/followup_20261128/midland_forecast_intake/REPORT.md) was issued on 19 May 2020 at 14:34 UTC. It forecast a stage crest of about 30.6 ft; the encoded crest time was 20 May at 06:00 UTC. For the linked gauge the [NOAA crest and USGS peak rows](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/followup_20261128/midland_stage_gate/REPORT.md) both list 20 May at 16:30 UTC. They give 35.05 and 35.14 ft, respectively, and 42,255 and 51,800 ft³/s. Neither forecast receipt nor a common historical vertical reference was verified. The later dam failures change the physical context; the indexed statement is not dam-failure guidance. No stage or timing error was assigned to this forecast under the locked gate.

The separate [DYNPOUND archive audit](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/followup_20261128/dynpound_intake/REPORT.md) identifies earlier site calibration and later same-site evaluation in the published USGS study. Converting a measured stage series into discharge is reconstruction, not forecasting an unseen hydrograph. The original model archive manifest could not be read through two tested metadata routes; there was no code replay or independent field assessment. In the [toy rating correction](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/synthetic/rating_clock/REPORT.md), the 16 exact scenarios cross two target mechanisms, widths, sampling steps and noise levels. Under a matching derivative mechanism, the noisy longer pulse at a unit step had static, past-only and future-using MAEs of 0.724, 0.997 and 0.500 (abstract units). Future samples canceled the invented alternating error. This is not a hydraulic simulation or an estimate of telemetry quality.

### P.2 Review workload and episode breadth (RQ1 and RQ3)

The [fictional queue](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/synthetic/episode_review_budget/REPORT.md) fixes six candidates and their marginal positive probabilities across five dependence laws. It assumes equal unit review cost, known episode membership and perfect recognition when a positive declaration is reviewed. The row-rank rule maximizes expected positive declarations. The spread rule first seeks one candidate per episode. The regression or classification models from earlier chapters are not fitted or scored here.

**Table P1. Fixed review quota: distinct episode hits at two dependence endpoints.** Values are expected counts, not percentages.

| Review quota | Within-episode law | Marginal rank | Episode spread | Best under stated law |
| --- | --- | ---: | ---: | ---: |
| 2 | Independent | 0.925 | 1.250 | 1.250 |
| 2 | Nested positives | 0.750 | 1.250 | 1.250 |
| 3 | Independent | 1.425 | 1.390 | 1.425 |
| 3 | Nested positives | 1.250 | 1.390 | 1.390 |
| 4 | Independent | 1.525 | 1.470 | 1.565 |
| 4 | Nested positives | 1.250 | 1.470 | 1.470 |

With two reviews, spread gives up 0.20 expected positive declarations while gaining 0.325 to 0.500 expected distinct positive episodes relative to marginal rank. With three and weak dependence, the second review in the most likely episode can be worth more than covering a new one. Exact enumeration checks all 60 rule-by-law ledger rows. No measured dependence or rule superiority on actual declarations is inferred. The historical matched-workload finding remains a comparison of declaration hits on the original cohort.

### P.3 Stock placement and missing observation sensitivity (RQ4 and RQ5)

The [two-stage stock fixture](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/synthetic/preposition_flex/REPORT.md) enumerates 45 placements of eight kits across two local stores and a common hub. At the fictional closure probability of 20%, placing 2/2/4 kits gives 65% expected least-zone coverage and 7.2 expected kits served, with a 25% floor. Local stock of 4/4/0 instead gives a 50% floor and six expected kits served. This assumes intact local stores and perfect knowledge of demand and access at dispatch. It does not quantify real closure risk, delivery or equity.

The [missing-score fixture](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/followup_20261128/rq5_attrition/REPORT.md) is a design check for the prospective human-only and hybrid contrast. With three planned pairs and three packets in each session, dropping one hybrid score allows a full-ledger difference from −1/90 to 1/10 even when the retained complete-pair mean is 1/12. These are exact [0,1]-completion bounds, not confidence intervals or a causal effect. An ethics-approved study must first define permitted record retention and deletion, keep observed zeroes distinct from absent scores and analyze the actual assignment unit. No participant data or AI-only comparison are used in the fixture.

## Appendix Q Further evidence on what was available to decide

**Table Q1. Follow-up source admission and fictional control results.** Rows are not pooled. Both coastal windows use Honolulu station 1612340; they are different generating episodes and share one gauge.

| Question | Selected result | Boundary | Evidence |
| --- | --- | --- | --- |
| Forward funding frame | 196 source area rows → 3 declarations → 1 storm | No funding outcomes or verified live receipt; not independent tail validation | [Frozen label-free frame](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/funding_rl/forward_frame/FRAME.tsv); [Documentary cutoff checks](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/funding_rl/q1_review_clocks/CUTS.tsv) |
| Coastal observation compatibility | 42 / 131 mm largest difference at common minutes, Chile / Japan | Preliminary one-minute vs verified six-minute; raw gauge elevation, not run-up or detided wave | [CO-OPS measurement ledger](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/physical/tsunami_observation_admission/results.json) |
| Coastal model edition | +9 min (Maule); Tōhoku exact Honolulu shift unknown | Pacific comparison panels were shifted; two timing-score exclusions | [NOAA product receipts](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/physical/tsunami_model_edition/findings.json) |
| Staged review at quota two | +0.050 if independent; -0.125 if nested | Same independent-assumption policy versus best fixed in each fictional law; expected true-hit episodes | [Exact staged review ledger](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/synthetic/adaptive_episode_review/RESULTS.tsv) |
| Recall with unverified nonalerts | 60.00% lower bound after 32 random audits and no observed misses | Conditional fictional finite-roster calculation; requires complete correct verification | [Finite audit ledger](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/synthetic/silent_miss_audit/BOUNDS.tsv) |
| Reserve aid to verify one zone | 45.00% vs 55.00%; 10 vs 12 met units | Fictional four-unit reserve with half arriving in time vs immediate dispatch under the nominal law | [Exact allocation policies and scores](https://github.com/leonmarienga/ML-thesis/blob/de5203213320443c6691ba4d3c2c2d6ae7270978/research/synthetic/reserve_demand_verification/results.json) |

### Q.1 Consequences for the next evaluation

For funding, widen the independent episode frame without opening the reserved FY2025 outcomes; require target maturity and the measured decision-time vintage. For physical validation, retain cadence, gauge deployment, units, datum, missingness, model edition and receipt provenance. For alerting, design an outcome-complete unalerted audit or report bounds with assumptions. For allocation, compare limited and full information separately and show the in-horizon cost of waiting. Do not present these modeled service quantities as observed deliveries or expand the approved scope of human evaluation.

## Appendix R Episode integrity, transfer sensitivity and scripted evaluation

**Table R1. Four checks on what may be scored or compared.** Their units differ and the rows are not pooled.

| Check | Reproduced result | Boundary | Evidence |
| --- | --- | --- | --- |
| FY2026 Q2 episode triage | 6 records in 2 new conservative purge sets; 3 unresolved possible links; 1 composite; 0/27 eligible | Label-free and provisional; no mature obligations or independent test | [Adjudication overlay](https://github.com/leonmarienga/ML-thesis/blob/287ad5f7e44ba1653bdd4394a575663f5f2360e9/research/funding_rl/forward_q2_episode/OVERLAY.json) |
| Guam archived gusts | 1/14 exact time matches for Mawar; 0/14 for Sinlaku; neither scored | Instantaneous test-status grids, not event-window maxima or authenticated public receipt | [Archived product audit](https://github.com/leonmarienga/ML-thesis/blob/287ad5f7e44ba1653bdd4394a575663f5f2360e9/research/physical/guam_ndfd_locator/REPORT.md) |
| Fictional runoff transfer | Median paired MAE delta -0.606, +0.449, +0.561; wins 12/0/0 of 12 in nominal, loss-shift, routing-shift | Eight training simulations per seed; paired held storm profiles shared by domains; not field skill | [All support sizes and sensitivity results](https://github.com/leonmarienga/ML-thesis/blob/287ad5f7e44ba1653bdd4394a575663f5f2360e9/research/synthetic/runoff_transfer/summary.csv) |
| Scripted tabletop replay | Final remaining stock: unaided 2, AI stand-in 0, hybrid 2; hybrid GREEN missing | Separate feasible zero, invalid shipment and no outcome; no participant or learned comparator | [Fictional three-regime replay](https://github.com/leonmarienga/ML-thesis/blob/287ad5f7e44ba1653bdd4394a575663f5f2360e9/research/followup_20261128/rq5_arm_replay/example_receipt.json) |

At 128 training simulations per seed, the simple intercept-only physics correction had lower median error than the fitted residual model in the wet subset under both shifts. The chosen comparison therefore depends on both the comparator and the mechanism defining the held domain. The model comparison uses idealized complete rainfall for every method, not an archived forecast available at dispatch.

In the tabletop replay, the closed zone has positive need. An otherwise feasible shipment to the open zone can still produce zero minimum coverage without being invalid. A shipment into the closed zone is infeasible and does not deplete stock. An unsubmitted round has no score under the fixture. These are software properties, not estimates of any group's decisions.

## Appendix S Evidence when verification is incomplete

**Table S1. Bounded comparisons and admissibility decisions.** The rows have different units, scopes and estimands; they are not pooled.

| Workstream | Audited result | Interpretation boundary | Exact evidence |
| --- | --- | --- | --- |
| RQ1/RQ3: monetary comparison | Exact-only mean −5.00; initial full-roster range [−17.50, 10.83]; certified range [6.00, 10.83]; full score 9.67 | Nine fictional declarations in six episodes; positive sign favors baseline. No independent funding or promotion claim. | [Fixed-roster scores](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/funding_rl/paired_verification_bounds/RESULTS.csv) |
| RQ2/RQ4: warning and gauge | Native KMD encoded issue 18 March 2026 at 16:44 UTC; WRA lists two positions for code 1GD03 about 4.57 km apart | Regional rainfall alert and river stage are not a bridge-level observation or original receipt. No physical score. | [Warning footprint](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/followup_20261128/ahero_warning_clock/REPORT.md); [Gauge admission](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/followup_20261128/nyando_gauge/REPORT.md) |
| RQ2: internal-process identification | Correctly bounded internal anchor covers 180/180 with 35 ambiguous; forcing a nearest fit under ±1 perturbation covers 145/180 | Invented two-store dynamics; cases include equal-rate controls. No field or intervention forecast. | [Exact process ledger](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/synthetic/serial_store/REPORT.md) |
| RQ4: reserve location | At 25% joint risk all depot minimizes expected unmet (7/4 units); at 35% all five local splits tie (2 units); 189 offline view states checked | Marginal surge risks both 50%; synthetic service and aggregate loss are not equitable or observed service. | [Archived decision grid](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/synthetic/joint_reserve/selection.csv); [Browser reproduction](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/followup_20261128/joint_reserve_view/verification.txt) |
| RQ5: paired test with missing score | Six fictional pairs, one missing hybrid score: mean remains positive, exact one-sided p ranges from 1/64 to 1/8 | Sharp no-effect null only, direction fixed before scoring; no effect estimate for actual people and no participant evidence. | [Complete and incomplete cases](https://github.com/leonmarienga/ML-thesis/blob/2efcde465268f6153c243b26783f3412e7ac30b3/research/followup_20261128/rq5_missing_inference/RESULTS.csv) |

These results support the next evidence checks, not expanded deployment. They should be read alongside the earlier admission checks and the original comparison controls rather than treated as new empirical validation.

## Appendix T Geographic support and service thresholds

**Table T1. Four separately scoped additions to the post-review evidence.** These quantities are not pooled.

| Question | Verified or reproduced result | Boundary | Evidence |
| --- | --- | --- | --- |
| RQ1/RQ3: Older funding records | DR-1008-CA USGS-002 is an exact locator; neither the Northridge nor Missouri search produced a signed comparable label | Aggregate obligation, cost shares and damage are not declaration-level signed obligations | [Funding document audit](https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/research/funding_rl/early_assignment_documents/REPORT.md) |
| RQ2: Dated tornado statements | Four NWS issues and twelve cutoff comparisons; Dec 15 Paducah 128 miles vs 165.6503-mile DAT record at Dec 17 | Part of a path is not its full extent; issue time is not a recipient clock | [Dated survey comparison](https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/research/physical/tornado_survey_clock/REPORT.md) |
| RQ2: Synthetic transfer | Hidden-core edge-anchor missing-cell MAE 1.008 to 0.612; peak error 1.167 to 2.753 | Eight seeds on shared held fictional profiles; no skill claim on measured winds or independent events | [Synthetic swath comparison](https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/research/synthetic/swath_survey_transfer/REPORT.md) |
| RQ4: Recipient routing | Split 80–100% vs dedicated 50–70% for basic joint service; all 50–70% for full service; all expect one unmet crate | Bounds are exact only in the fictional all-or-nothing route model with the stated marginals; no field calibration | [Exact dispatch replay](https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/research/synthetic/service_threshold_routing/REPORT.md); [Offline explorer verification](https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/research/followup_20261128/service_threshold_view/REPORT.md) |

A documented issue time preserves the identity of a historical product, but these checks do not establish contemporaneous use. The logistics explorer was verified against an exact ledger in an offline browser at three screen widths; this is not an accessibility study or deployment.

## Appendix U Joint route disruption and validation boundaries

**Table U1. Follow-up evidence, simulated sensitivity and software checks.** Each row supports a different type of claim.

| Question | Result | What the result cannot establish | Evidence |
| --- | --- | --- | --- |
| RQ1/RQ3: comparable labels | Four 1992 cyclone declarations, three episodes, zero comparable signed labels; separate locator for 1993 EPA assignment files | Scoped reimbursement is not a signed FEMA total; locator does not prove contents | [1992 primary-source audit](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/funding_rl/cyclone_1992_funding/REPORT.md) |
| RQ1/RQ3: split integrity | Six fixtures and twelve link realizations detect quarantine through off-frame links and possible held-only group merges | Conditional on manifest and hypothetical roles; no historical re-score | [Episode overlap screen](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/funding_rl/episode_admission/REPORT.md) |
| RQ2/RQ4: local observability | Five Ahero records lack usable buffer data; sixth excludes the exact bridge sample | No observed bridge status, usable access clock or flood time series | [Ahero radar census](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/followup_20261128/ahero_warning_week_census/REPORT.md) |
| RQ2/RQ4: traffic scope | Paired I-40/I-26 reports and I-81/I-77 detour advice; reported I-26 width limit falls from 12 to 10 ft | Indexed official notices, not trip or capacity measurements | [Helene records crosswalk](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/followup_20261128/helene_joint_route/REPORT.md) |
| RQ4: joint failure | 10.90% shared versus 4.75% independent detour or 11.50% under weak detour success during bridge closure | Constructed dependence scenarios, not field probabilities or recommendation | [Exact detour ledger](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/synthetic/shared_bridge_redundancy/REPORT.md) |
| RQ5: matched scoring | Common score and timed review boundary; advice only in hybrid review; one final accepted across sixteen concurrent fixture requests | No human participants, durable multi-worker agreement or end-to-end production validation | [Fictional application boundary](https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/research/followup_20261128/rq5_app_boundary/REPORT.md) |


## Appendix V Timing and causal stock safeguards

**Table V1. Follow-up checks and the claims they support.**

| Question | Verified result | Boundary | Evidence |
| --- | --- | --- | --- |
| RQ2/RQ3: synthetic warning timing | Identical peaks, six-hour target varies in 73/96 configurations | No observed forecast or warning skill | [Routing timing](https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/research/synthetic/routing_timing/REPORT.md) |
| RQ2/RQ3: authentic stage windows | Twenty complete negative pairs; separate unpaired positive observation | No threshold timing error or verified user receipt | [Saint Helena witness](https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/research/streamflow_vintage/shec1_threshold/REPORT.md) |
| RQ5: independent comparator | Thirty-six causal AI paths; ten gaps against future information | Fictional cases only, not an experiment on people | [Independent AI-only dispatch](https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/research/followup_20261128/rq5_independent_ai/REPORT.md) |
| RQ4/RQ5: reservation | Minimum coverage protected while immediate volume falls | Dependent on assumed access distributions and objective | [Causal stock reservation](https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/research/synthetic/inventory_reserve/REPORT.md) |
| RQ1/RQ3: historical provenance | H-16-95 page locators; two Georgia candidates | State shares are not signed federal labels | [FEMA audit crosswalk](https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/research/funding_rl/northridge_inspector/REPORT.md) |



## Appendix W Evidence admission across rainfall, funding and route decisions

### W.1 Why a finer observation does not guarantee a better prediction (RQ2)

A same-station check used 288 five-minute end timestamps for Asheville 13 S on 27 September 2024 UTC. Their totals matched all 24 hourly records and summed to 142.2 mm. The highest observed aligned quarter-hour contained 11.9 mm; splitting the largest hourly total uniformly into quarters would yield 7.8 mm. The two resolutions were from the same monitoring system. Their agreement checks temporal aggregation, not independent gauge accuracy, catchment-wide rainfall or what an emergency planner knew at the time. [NOAA extract and exact replay](https://github.com/leonmarienga/ML-thesis/blob/00076a5236e97a18b96277d7ef522ddfc4779a3a/research/physical/uscrn_helene_subhour/REPORT.md).

A separate simulation kept the two hourly totals fixed within each stratum and enumerated 8,649 possible within-hour profiles. Adding the first 20 minutes of each hour narrowed the average structural peak bound from 3.206 to 1.144 depth units per step under the nominal mechanism. With slower release, the finer bounds covered 260 rather than 3,656 of the same 8,649 peaks; the finer method also produced 2,465 false alerts at the fixed threshold. These counts describe a constructed stress test. They are not a measured alert frequency or an attribution of the Helene response. Compare observation support and transfer across mechanisms before interpreting a narrow interval as confidence. [Synthetic design and replay](https://github.com/leonmarienga/ML-thesis/blob/8349ffbca7ee638c45a4a33b6df8de7f79685387/research/synthetic/rainfall_coarsening/REPORT.md).

Reynolds Mountain East was withheld from a rainfall-only comparison. The nearest legacy precipitation gauge ends before the available metadata-described companion phase and snow-storage series begin; the longer candidates lack verified basin and measurement-site equivalence. The companion phase estimates are model-derived. A separate mass-balance fixture allowed the same 18 mm of conceptual liquid input to arise from 12 mm rain plus 6 mm melt or from 0 mm rain plus 18 mm melt. That ambiguity concerns simplified water supply before infiltration and routing, not measured discharge. [Authentic lineage and synthetic bounds](https://github.com/leonmarienga/ML-thesis/blob/6d68c86038f5179d8f9d1d4f38cf42859bfeabb2/research/physical/reynolds_phase_gate/REPORT.md).

### W.2 Accounting uncertainty is distinct from forecast uncertainty (RQ1 and RQ3)

A fictional funding audit held both predictors fixed and varied only signed corrections to the evaluation targets. Under the specified mixed net corrections with the largest episode still unresolved, the episode-weighted paired MAE contrast ranged from −$40M to +$26.67M. Both signs were attainable; the interval bounds were not probabilities. An accounting horizon, declaration identity, signed net obligation and rule for assigning tail membership must be fixed before interpreting model-error differences. This test does not change the real fixed 20× candidate, the outcome-conditioned 91.01% Track A result, or the 143-case FY2025 embargo. [Signed-revision fixture](https://github.com/leonmarienga/ML-thesis/blob/2231b7c331f17d4b9589d8b5f294c44ddc7a4837/research/synthetic/signed_target_revision/REPORT.md).

### W.3 Route geometry and admissibility at dispatch (RQ4)

The route fixture scored 64 paired fictional dispatch cases on the same underlying physical states. Routing on cached and later maps gave the same marginal arrival total, 32 each, with 28 different paired arrival outcomes. In 56 cases the later-map recommendation depended on a road absent from the cached map. Although some later-map trips were faster where both arrived, paired arrival conditioning and unavailable information prevent a decision-time performance interpretation. In the prototype, preserve the map snapshot, policy restrictions and evidence of physical passability as distinct fields. The fixture does not establish any actual road closure, aid delivery or human–AI treatment effect. [Map-vintage fixture](https://github.com/leonmarienga/ML-thesis/blob/dc8c78a80170ef01f688c017a6dcc7339262e37e/research/prototype/map_topology_vintage/REPORT.md).

The shared rule for these cases is to authenticate the reference and the information available at the decision separately. The authentic results here establish observation or source properties; numerical comparisons from the constructed fixtures establish sensitivity under their stated assumptions. Neither supplies an independent validation of FEMA prediction, a live allocation policy, or a participant comparison.

### W.4 Obligation maturity after day 180 (RQ1 and RQ3)

The FEMA common operating pictures for Hurricane Fiona (DR-4671-PR) provide a documentary test of whether late reports can be treated as final labels. The major declaration was effective on 21 September 2022. In the [February and March source comparison](https://github.com/leonmarienga/ML-thesis/blob/7a32609760a1a799306ce684a7b0b89052a9aaf6/research/funding_rl/fiona_cop_revisions/REPORT.md), reported Mission Assignment obligations moved from \$53.21 million on day 146 to \$523.61 million on day 188 while the reported original assignment count stayed at 56. The summary reached \$1,183.22 million on day 244. Across days 244, 258 and 279, the original assignment count and agency count remained at 60 and 23, respectively, and the four displayed open-row amounts summed to \$1,176,692,980 at each snapshot. The summary first rose by \$12,306, then fell by \$3,862 in the last interval, when reported expenditures rose by \$41,352,778. These are changes in printed report values, not a signed reconciliation. See the [later source comparison](https://github.com/leonmarienga/ML-thesis/blob/52bad06884c9c8f0e7a26e149f81751258b00a4f/research/funding_rl/fiona_cop_late/REPORT.md), which links to the primary FEMA pages.

The latter two presentations were dated 7 and 14 calendar days after their internal system snapshots. Neither date establishes when a decision-maker could use the information. The stable visible rows do not explain changes to the summary; the suffixed agency-cell labels do not identify a certified signed action history. The record is withheld from prediction and outcome evaluation. For independent comparisons, predefine a common accounting horizon, reconcile signed actions within declaration and scope, and retain internal, publication and receipt clocks as distinct fields. This case shows that a day-180 cutoff alone cannot certify finality; it does not rule out a comparable day-180 target defined and verified explicitly. All five snapshots are from a single disaster episode.

### W.5 From units delivered to complete household service (RQ4 and RQ5)

A separate fictional allocation fixture holds demand fixed: each household needs items A and B. Let $n$ denote households in one zone, $k$ verified joint kit recipients, and $a$ and $b$ the numbers of households among the remaining $n-k$ that received loose A and loose B. The sharp complete-service interval is

$$
\left[k+\max\{0,a+b-(n-k)\},\; k+\min\{a,b\}\right].
$$

The lower endpoint follows from the available distinct recipient slots; the upper follows from the smaller loose-recipient set. Disjoint or nested sets, subject to those slots, attain the endpoints. The exercise compares minimum complete service across two zones under the explicitly independent constructions of recipient sets within zones. These are logical bounds rather than probabilities.

At a budget of eight handling slots and one extra slot per kit, the selected volume-first plan delivers eight units and guarantees no complete pair in the worst-served zone. The guarantee-first plan sends seven units and guarantees one pair, or one of four households per zone. At zero extra overhead, two plans with the same delivered total and per-zone and per-item marginals can guarantee zero versus two pairs per zone. The result depends on the fixed tie-break and assumptions about verified receipt, no duplicate items and no post-receipt loss. The [synthetic experiment](https://github.com/leonmarienga/ML-thesis/blob/ceaa6be61a934680defa45e34a59b2d2849868bd/research/synthetic/paired_household_service/REPORT.md) enumerated 9,609 feasible decision/cell combinations. The separate [offline prototype module](https://github.com/leonmarienga/ML-thesis/blob/67211f31607c0291aa4e3f91950225e7052012cc/research/prototype/paired_service_view/REPORT.md) presents volume, guarantee and possibility side by side and exports the selected scenario. Its browser check covered 42 local JSON downloads. A dispatch manifest cannot substitute for receipt evidence. No real households, field effectiveness, or comparison of human and AI decision quality were measured.
