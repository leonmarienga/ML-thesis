# Funding estimation RL experiment registry

This branch is separate from frozen Track A, the companion nearest-neighbor/tabular allocation branch, and the fixed supervisor manuscript. It may not be merged into main without authorization. The completed funding-outcome experiments cover FY2010–24 only. Later source audits and fictional design studies do not add labels to those experiments. The separate FY2026 metadata frame has no funding labels; the 143 reserved FY2025 outcomes stay closed.

| ID | Question | Status and next evidence |
| --- | --- | --- |
| RL-01 | Original monetary specialists | Forward-adapted specialists re-fit with exact archived router probabilities and fold rules; 376 held records and all author-reported selected amount variants reproduced within one cent. Frozen historical LFYO is a separate descriptive anchor, not the training or operational baseline. |
| RL-02 | Rewards-only amount agent | Completed v1 one-step amount pilot; worse than training median at primary seed. No wholly RL-only router. |
| RL-03 | RL model selection | Completed v1; sampled selector worse than same-state full-information selector. |
| RL-04 | RL amount correction | Completed v1; sampled correction beat uncorrected v1, lost to same-state full-information correction. |
| RL-05 | Supervised correction | Completed v1; include bounded median log-residual and supervised same-action full information. |
| RL-06 | Contextual bandit vs supervised selection | Completed v1; primary sampled policy underperformed full-information controls in both prespecified contrasts. |
| RL-07 | One shared six-band agent | Completed v1 shared hierarchy; no predictive gain over full-information controls. |
| RL-08 | Separate band agents | Partial: tested local models only where 20 OOF groups existed. All three rare bands backed off in all years. |
| RL-09 | Fixed vs adaptive selection | Completed v1; fixed OOF-selected model slightly outperformed the full-information adaptive selector. |
| RL-10 | Statistical baselines | Completed v1 against both medians and trained global controls; no promotion. |
| RL-11 | Sequential time-valid correction | Blocked pending authentic feature snapshots and their independently verified availability clocks. Row order alone is not a sequential environment. This gate is not bypassed with fabricated repeated observations. |
| RL-12 | Rewards and actions | Completed historical one-step sensitivity: [results](REWARD_ACTION_RESULTS.md). Sampled correction lost all six point comparisons; five adjusted descriptive intervals excluded zero. No promotion. |
| RL-13 | Training seeds | Completed five v1 training seeds per sampled policy. Material variation in amount MAE; no seed selected from holdout. |
| RL-14 | Misclassification sensitivity | Partial: RL-01 true-band oracle plus v1 descriptive correct/misroute strata; not causally identified. |
| RL-15 | Physical severity | Completed [retrospective amount-only ablation](PHYSICAL_CONTROLLER_RESULTS.md) with fixed metadata router and coverage-only control; neither primary interval established a gain. No verified decision-time physical arm. |

**Static v1 complete and verified:** see [STATIC_RESULTS.md](STATIC_RESULTS.md). No RL arm promoted.

**Controller input gate passed.** See [OOF_LEDGER.md](OOF_LEDGER.md) for 910 nested inner OOF rows and 376 held candidate rows, fixed feature boundaries, and full membership. [STATIC_PROTOCOL.md](STATIC_PROTOCOL.md) is locked before static controller scoring. Upper predicted bands 4–6 have fewer than ten distinct inner OOF episodes in every outer year and cannot have independent agents under this design.

**Archived-router extension blocked at the declared parity gate.** [Nested router diagnostics](NESTED_ROUTER_GATE.md) matched five of six folds under CI numeric pins and all classification decisions, but the FY2022 probability difference exceeded the fixed tolerance. No alternate controller result was generated.

The three/four/six/eight/data-driven [band-count check](BAND_COUNT_RESULTS.md) is completed on a common target-blind Extra Trees recipe. Several arms improved on that fixed-six comparator, but this does not supersede the original nested router or prove a general architectural advantage. The simple global hurdle had the lowest observed overall MAE.

A [matched-workload catastrophic screen](MATCHED_SCREEN_RESULTS.md) compared fixed six against direct binary Extra Trees and logistic regression. At the primary 40-review quota all three found the same 11 of 13 positives, with 29 false alerts each. This is a completed historical comparison, separate from dollar estimation and not evidence of prospective equivalence.

## Post-experiment evidence admission

- [Q1 FY2026 metadata-only roster](forward_frame/REPORT.md) and [announcement audit](q1_review_clocks/REPORT.md): three declarations are one storm, outcomes unopened and not mature. No verified first release or recipient clock; no comparative estimate. This is not a funding experiment or a way around the FY2025 embargo.
- [Staged review under miscalibrated dependence](../synthetic/adaptive_episode_review/REPORT.md) and [random verification of nonalerts](../synthetic/silent_miss_audit/REPORT.md) are fictional design evidence, not re-estimated catastrophic performance. Preserve the matched historical results separately. Require exact episode grouping and complete comparable verification before reporting recall on any later sample.
- No results promote the fixed 20× candidate, reopen the isolated FY2022 numeric gate, or remove the trajectory requirement for RL-11.

## Gates for new comparisons

Use earlier-year episode-purged outer folds on the same declarations. Construct inner predictions strictly inside each purged outer training set using earlier years, refitting routers, feature transforms and candidate models for each inner fold. Do not simply pool archived inner predictions if their training included an outer-held episode. Preserve all fold memberships and run held-label mutation invariance. At inference, agents see neither actual funding nor actual band. Track apparent gain in each band with support and no automatic promotion from this previously examined historical cohort.

Start with the existing forward original-specialist recipe and minimally fixed metadata inputs. Mark whether the identical nested metadata choice can be reproduced in early folds. If early fold undersupport forces a different recipe, fix it for all compared controllers, publish the archived original as an anchor, and do not attribute performance differences to the controller alone across different routers. Document the workbook's retrospective target vintage limitation. A static funding prediction as a one-step contextual decision does not establish the need for multi-step RL.

Record MAE, RMSE, R² where defined, median and log absolute errors, signed errors and counts, true/predicted band and tail strata, group-bootstrap contrasts and influential episode deletions. If predicting risk/classes, report macro/balanced scores, class recall/confusion, tail detection and calibrated probabilities only where support permits. Log rewards, training cost and seed stability. Freeze primary comparisons before scoring and label sensitivity analyses. Downstream allocation and approved participant comparisons have separate estimands; do not equate obligations with need or a simulation with human behavior.

**FY2022 dispatch cross-check:** [The Batch 5/11 CPU-feature mask did not open the separate nested-router transfer gate](router_dispatch/REPORT.md). All four isolated checks exceeded 1e-12 and none changed routing decisions. No OOF or controller output was generated.
