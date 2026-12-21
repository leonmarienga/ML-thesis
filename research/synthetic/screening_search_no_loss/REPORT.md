# Reusing positive cases in a search for zero-loss exclusions

**Fixed synthetic design sensitivity, not a historical fit.** Suppose every candidate exclusion rule retains each genuinely positive independent episode with probability 0.90. The rule therefore loses positives in the population. Within a rule block the search versions are exact duplicates; blocks are independent in this calculation. This models two simplifying dependence structures, not the real dependence of feature combinations. A check on a single fixed rule sees zero losses with probability q = 0.9^n for n positive episodes. A search over m independent blocks sees at least one zero-loss rule with probability 1 − (1 − q)^m. The probabilities do not estimate the quality of any FEMA or DFA rule.

| Fictional positive episodes | One fixed block | 8 blocks | 32 blocks | 128 blocks |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 43.05% | 98.89% | >99.99% | >99.99% |
| 16 | 18.53% | 80.59% | 99.86% | >99.99% |
| 32 | 3.43% | 24.39% | 67.31% | 98.86% |
| 64 | 0.12% | 0.94% | 3.70% | 14.02% |

A rule selected for a flawless screen on the original data still has probability q of being flawless in a **fresh**, equally sized test in this symmetric fictional design. For example, 32 genuinely independent search blocks over the same 32 positive episodes yield about a 67% chance of finding a flawless rule, whereas a single locked eligible rule beats the zero-loss observation criterion again on new episodes only about 3.4% of the time. This is about claiming **no loss**, not evidence that a specific 70% or 80% minimum fails. It uses only positive episodes and makes no precision or workload statement. Mission rows belonging to a common disaster cannot automatically be counted as independent episodes. The number of named features is not the number of independent candidate blocks, and this design does not infer effective multiplicity for the actual project.

**Application to a future router:** preserve every considered family, encoding and ordered exclusion. Select in earlier, episode-purged training folds and refit the whole pipeline there, rather than selecting rules on the held year. Before examining a fresh fold lock the chain, evidence cutoff, recall and review-workload gates; emit positive and negative feedback and final route plus specialist outcomes. A candidate-retention rate is not exact-band recall, and the downstream specialist cannot recover a case dropped by all routes. If no independent episodes remain, report all scores as development diagnostics and do not promote. These conclusions do not require rerunning or modifying the ongoing mission-level analysis.

Reproduce with `node research/synthetic/screening_search_no_loss/fixture.mjs`. Hosted JavaScript executed 16 design cells; integer rational arithmetic (display values truncated at 14 decimal places) agreed with an independent recursive union calculation to within 2e−14. No real records, FY2025 outcomes, model promotion, supervisor package change, or native-runtime claim.
