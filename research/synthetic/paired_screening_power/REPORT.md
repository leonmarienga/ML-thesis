# Planning a paired rare-disaster screening comparison

How much evidence is needed depends on how often two policies make different decisions. In this fictional planning range, a candidate that wins 70% of disagreements first reaches 80% power at **416 independent positive episodes** if the policies disagree 10% of the time, versus **83** if they disagree 50% of the time. Those assumptions imply different true sensitivity gains (4 and 20 percentage points respectively). Neither disagreement rate nor effect was estimated from the thesis archives.

The [locked protocol](PROTOCOL.md) uses one fixed binary decision per policy per eligible positive episode. Let D be discordances, and attribute a discordance to the candidate if it uniquely detects that episode. At the null of equal conditional win probability, the upper tail of a Binomial(D, 0.5) determines the nonrandomized one-sided rejection at 5%. With fewer than five discordances even an all-win result cannot reject: the probability of all wins is 2 to the power −D. Raw declaration counts, or repeated observations of the same disaster, do not replace independent pairs.

The design varies true discordance d and conditional win rate w and averages over both the random number of discordances and the random number of wins among them. The paired true sensitivity advantage in this model is d × (2w−1). The table gives the **first** number of independent positive episodes crossing 80% / 90% model-based power.

| Discordance d | Conditional wins 60% | Conditional wins 70% | Conditional wins 80% |
| --- | ---: | ---: | ---: |
| 10% | 1,629 / 2,216 | 416 / 560 | 185 / 244 |
| 25% | 651 / 886 | 166 / 223 | 74 / 97 |
| 50% | 326 / 443 | 83 / 111 | 37 / 48 |

If discordance count were fixed rather than random, the first numbers of discordant pairs would be 158/213, 37/53 and 18/23 respectively. The unconditional numbers are not obtained by just dividing these counts by the expected discordance rate. For instance, the 25% / 70% setting's model-based size at N=166 is 0.03694443, below nominal 0.05 because the test is discrete.

## Verification and limits

```sh
python -I -B run.py > /tmp/paired-screening-power.csv
cmp /tmp/paired-screening-power.csv sensitivity.csv
python -I -B check.py sensitivity.csv
```

A separate Pascal-count and Decimal implementation verifies the critical values, all 18 crossing rows and the all-ties control. It independently scans every earlier cohort size and checks the crossing and previous cohort at high precision. The calculation uses no observed cases. The selected alternatives are illustrations, not recommended acquisition quotas, estimates of available independent FEMA episodes or evidence that the historical 20× candidate merits promotion.

A real matched-policy test must specify the endpoint, overlap policy, fixed threshold or externally matched review workload, one decision per independent episode, and eligible as-of evidence before seeing held outcomes. A cohort containing only positives estimates neither false-alert burden nor monetary MAE; those require separate prespecified evidence. A cohort-wide top-k rule can couple decisions across episodes, and chronological drift can break the iid design, in which case these power numbers do not apply. The calculation does not authorize outcome access or optional stopping.
