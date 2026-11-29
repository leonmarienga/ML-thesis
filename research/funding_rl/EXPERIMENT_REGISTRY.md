# Funding estimation RL experiment registry

This branch is separate from frozen Track A, the companion nearest-neighbor/tabular allocation branch, and the fixed supervisor manuscript. It may not be merged into main without authorization. Historical data and all artifacts here are FY2010–24 only; the 143 reserved FY2025 outcomes stay closed.

| ID | Question | Status and next evidence |
| --- | --- | --- |
| RL-01 | Original monetary specialists | Forward-adapted specialists re-fit with exact archived router probabilities and fold rules; 376 held records and all author-reported selected amount variants reproduced within one cent. Frozen historical LFYO is a separate descriptive anchor, not the training or operational baseline. |
| RL-02 | Rewards-only amount agent | Queued. Single-decision objective; compare with a matched supervised model of the same class and a simple median. |
| RL-03 | RL model selection | Queued; needs fold-local OOF predictions from the fixed candidate library. |
| RL-04 | RL amount correction | Queued; fixed, bounded actions including no change; use only OOF residuals. |
| RL-05 | Supervised correction | Queued; compare matched inputs with RL-04 and a no-correction control. |
| RL-06 | Contextual bandit vs supervised selection | Queued; full-information offline action losses vs explicitly sampled learning where relevant; match support and inspect equivalence. |
| RL-07 | One shared six-band agent | Queued; context is predicted band and base uncertainty, not actual band. |
| RL-08 | Separate band agents | Conditional on training-only independent episode support; sparse upper bands use the registered shared fallback. |
| RL-09 | Fixed vs adaptive selection | Queued; select fixed model using identical OOF training rows. |
| RL-10 | Statistical baselines | Training and predicted-band medians verified in RL-01; additional matched tests queued. |
| RL-11 | Sequential time-valid correction | Blocked pending authentic feature snapshots and their independently verified availability clocks. Row order alone is not a sequential environment. This gate is not bypassed with fabricated repeated observations. |
| RL-12 | Rewards and actions | Queued; predeclare variants; dollar MAE and log/cost-sensitive alternatives are separate metrics/objectives. |
| RL-13 | Training seeds | Queued; keep split/roster fixed and record at least five independent training seeds when meaningful and feasible. |
| RL-14 | Misclassification sensitivity | Actual-band diagnostic reproduced for RL-01; subsequent models use predicted routing first and report true-band diagnostic separately. |
| RL-15 | Physical severity | Queued; a retrospective enriched arm must remain separate from any clock-admissible arm. |

**Controller input gate passed.** See [OOF_LEDGER.md](OOF_LEDGER.md) for 910 nested inner OOF rows and 376 held candidate rows, fixed feature boundaries, and full membership. [STATIC_PROTOCOL.md](STATIC_PROTOCOL.md) is locked before static controller scoring. Upper predicted bands 4–6 have fewer than ten distinct inner OOF episodes in every outer year and cannot have independent agents under this design.

The separate three/four/six/eight/data-driven band comparison stays queued with fold-local cutpoints and shared tuning budgets. The companion KNN result is not an implementation of these original specialists.

## Gates for new comparisons

Use earlier-year episode-purged outer folds on the same declarations. Construct inner predictions strictly inside each purged outer training set using earlier years, refitting routers, feature transforms and candidate models for each inner fold. Do not simply pool archived inner predictions if their training included an outer-held episode. Preserve all fold memberships and run held-label mutation invariance. At inference, agents see neither actual funding nor actual band. Track apparent gain in each band with support and no automatic promotion from this previously examined historical cohort.

Start with the existing forward original-specialist recipe and minimally fixed metadata inputs. Mark whether the identical nested metadata choice can be reproduced in early folds. If early fold undersupport forces a different recipe, fix it for all compared controllers, publish the archived original as an anchor, and do not attribute performance differences to the controller alone across different routers. Document the workbook's retrospective target vintage limitation. A static funding prediction as a one-step contextual decision does not establish the need for multi-step RL.

Record MAE, RMSE, R² where defined, median and log absolute errors, signed errors and counts, true/predicted band and tail strata, group-bootstrap contrasts and influential episode deletions. If predicting risk/classes, report macro/balanced scores, class recall/confusion, tail detection and calibrated probabilities only where support permits. Log rewards, training cost and seed stability. Freeze primary comparisons before scoring and label sensitivity analyses. Downstream allocation and approved participant comparisons have separate estimands; do not equate obligations with need or a simulation with human behavior.
