# Adaptive screening can lose to a fixed review plan

**Tested scope:** fictional review queues only. This extends the earlier one-shot [episode-workload comparison](../episode_review_budget/REPORT.md) to a new information structure: a reviewer can decide what to inspect next based on prior noisy flags, without seeing truth. It does not train a predictor or retest historical data.

## Method

The [protocol](PROTOCOL.md) fixes six marginals, quotas of 2–4, and five within-episode dependence laws. Test perfect recognition and a deliberately noisy flag with 80% sensitivity and 20% false-positive rate. Flag errors are independent conditional on truth. An episode counts as hit if at least one checked row is both flagged and truly positive; separate counts track episodes with flags but no such recognized case. The decision rule sees only flags, not reward labels. Compare matched-budget marginal rank, best fixed subset under the actual law, adaptive decisions designed for independence, and adaptive decisions designed under the actual law. Known distributions are references, not validated input models.

The [planner](run.py) integrates each episode's hidden positives over the observed flag history, then computes the exact best next check recursively, retaining no next-step look-ahead beyond the assumed probability law. The recursion sums unnormalized objective contributions over the two possible flags. Open-loop optima enumerate all fixed subsets; ties favor earlier input IDs. The [independent simulator](verify.py) expands the full latent truth/signal law, follows each shipped policy without importing the planner, and checks 120 score rows, all relative differences, and absence of repeated reviews. It constructs nested laws from ordered threshold intervals as a separate calculation. Across the ten sensor/dependence combinations it enumerates 20,800 atoms (including zero-weight combinations), with probability normalization and all supplied marginals verified. All comparisons use exact fractions; no random seed or Monte Carlo interval.

## Results and interpretation

| Flags | True within-episode relationship | Quota | Best fixed | Staged, assumes independence | Staged, knows law |
| --- | --- | ---: | ---: | ---: | ---: |
| Perfect | Independent | 2 | 1.2500 | 1.3000 | 1.3000 |
| Perfect | Nested | 2 | 1.2500 | 1.1250 | 1.2500 |
| Perfect | Independent | 3 | 1.4250 | 1.5525 | 1.5525 |
| Perfect | Nested | 3 | 1.3900 | 1.3025 | 1.3900 |
| Noisy | Independent | 3 | 1.2240 | 1.2844 | 1.2844 |
| Noisy | Nested | 3 | 1.1120 | 1.1692 | 1.1848 |

Values are expected true-hit episodes, not classification accuracy. Under the independent perfect model at quota two, staging checks A1 then B1 after a positive, otherwise A2. In the perfectly nested world a negative A1 implies a negative A2; reusing the independence policy then loses **0.125** expected hits to fixed coverage. With perfect recognition the mismatched rule loses in six of 15 cells. With noisy flags it loses in two of 15, including **−0.028** for the nested quota-two case. A negative noisy flag can miss a true case, and distinct checks can recover it; that is one mechanism for a benefit of redundant checking even near nested truth. It does not vindicate treating independent flags as independent disasters.

With nested truth and noisy flags at quota three, the matched adaptive reference gains **0.0728** true-hit episodes against the fixed reference, while episodes with false flags only increase from **0.1920 to 0.3038**. More true discoveries and more false-only flags can occur together. The assumed cost model values true hits alone; this trade-off must be made visible before a policy could be justified. The 23 of 30 positive matched-adaptive gains are constructed under the actual law and cannot be cited as evidence of field improvement. There is no fitted dependence, reviewer reliability, response time, real declaration history, or participant data. Preserve the negative results; do not promote either staged design on these fixtures.

Rebuild from this directory with `python -I -S run.py` and verify using `python -I -S verify.py`. [Results](RESULTS.tsv) preserve all exact metrics and [policies](POLICIES.json) preserve case choices from observed histories. No FY2025 outcomes, operational guidance, budget action, prototype release or model benchmark modification.
