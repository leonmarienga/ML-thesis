# What should a fixed review quota count: declarations or disaster episodes?

**RQ1/RQ3, synthetic decision sensitivity, 3 December 2026.** The [historical matched-workload result](../../funding_rl/MATCHED_SCREEN_RESULTS.md) reported declaration-level hits; the 13 positive declarations spanned 11 episode groups. There is no correction to that result here. In a fictional queue, dependence between declared outcomes can change which declarations are worth reviewing if the objective is to identify **distinct** positive episodes rather than maximize the number of positive declarations.

## Method

The [protocol](PROTOCOL.md), written before calculation (SHA-256 `41fc0155f557fa4ee565609e4799c74e0be52d6d2601cc44412ec1fd4431f2d6`), fixes six candidates, three quotas, five joint laws and four policies. A review of a positive declaration perfectly identifies a positive in its own episode. All review costs are one; episode membership and probabilities are known in this synthetic exercise. If both declarations with probabilities a >= b in an episode are selected, the expected distinct-hit contribution is a + (1-r)b(1-a), versus a+b expected positive declarations. Here r is a mixture weight, not the Pearson correlation or a fitted quantity. The known-law reference optimizes the same forecast objective with the scenario's joint law known but without access to realized labels.

## Selected results

| Quota and law | Marginal-rank positive declarations | Marginal-rank distinct episodes | Spread/maximin distinct episodes | Known-law distinct episodes |
| --- | ---: | ---: | ---: | ---: |
| 2, independent | 1.450 | 0.925 | 1.250 | 1.250 |
| 2, nested positives | 1.450 | 0.750 | 1.250 | 1.250 |
| 3, independent | 1.950 | 1.425 | 1.390 | 1.425 |
| 3, nested positives | 1.950 | 1.250 | 1.390 | 1.390 |
| 4, independent | 2.150 | 1.525 | 1.470 | 1.565 |
| 4, nested positives | 2.150 | 1.250 | 1.470 | 1.470 |

At quota 2, spread drops 0.20 expected positive declarations but reaches 0.325 to 0.500 more distinct episodes than ranking by marginal probability. At quota 3, the second A declaration adds 0.175 expected distinct hits under independence, slightly above C's 0.14; after the mixture weight exceeds 0.20, C adds more. At quota 4, the known-law optimum can mix redundancy and breadth: it picks two A declarations and covers B and C at r = 0, 1/4 and 1/2, then covers A, B, C and D at 3/4 and 1. A universal one-per-episode rule is not optimal even when the decision objective is episode coverage. Spread and maximin happen to agree at the specified budgets and laws. The [full ledger](results.csv) retains the alternatives and their opportunity costs, including the cases where the simpler rules lose.

## Reproduction and thesis interpretation

    python -I -S calculate.py | cmp results.csv
    python -I -S verify.py results.csv

The primary calculator uses union probabilities. The separate verifier enumerates the full 64-state joint law at each of five mixture settings, confirms normalization and all 30 marginals, and independently recomputes all 60 ledger rows, selections and regrets. Both scripts use only the Python standard library.

For an eventual independent screening evaluation, preregister whether reviews are intended to identify declarations or distinct episodes (and what a hit means). Report both at a matched budget, with episode membership available before the selection time and uncertainty about dependence separated from calibrated marginal risk. The optimum in this fixture is not a ranking recommendation: neither the probabilities nor their dependence are fitted or operational, the costs and verification are idealized, and the queue is static. No rerun or repurposing of historical test rows, FY2025 labels, funding calibration, model promotion, or evidence of reduced humanitarian harm.
