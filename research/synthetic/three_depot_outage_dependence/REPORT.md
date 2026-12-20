# Three-depot dependence and an on-time service floor

**Fictional prepositioning experiment.** Fixed local and joint-pair outage rates do not fix a two-zone service floor. Three shutdown indicators each have probability 1/2, and each pair shuts together with probability 1/4, in all nine constructed laws. Their three-way dependence varies; the all-out probability ranges from 25% to zero. Using the independently distributed version for planning is one assumption, not a consequence of knowing those pairwise rates.

Two zones need four units each. Preposition eight units before outages are known. Local depots serve their own zones only; the alternate central depot can dispatch to either after the state is known, but only its first three or four units can arrive by the deadline. The first-stage alternatives are all 45 integer placements, with equal stock and no costs or transfers. The second stage maximizes least-zone units and then total units, using the same information for every placement.

| On-time central cap and placement (A/B/central) | All-out 25% | Independent, all-out 12.5% | All-out 0% |
| --- | ---: | ---: | ---: |
| 3; 4/4/0 | 25% | 25% | 25% |
| 3; 3/3/2 | 75% | 50% | 25% |
| 3; 2/2/4 | 75% | 50% | 25% |
| 4; 4/4/0 | 25% | 25% | 25% |
| 4; 3/3/2 | 75% | 50% | 25% |
| 4; 2/2/4 | 75% | 62.5% | 50% |

Cells give the probability that **both** zones receive at least two units on time. At capacity four, every shown placement averages four of eight total units despite differing floor reliability. At capacity three, 2/2/4 averages 3.5 units and has lower expected least-zone units than 3/3/2 in every law, although their floor probabilities tie. Independence at capacity four gives 62.5% for the 2/2/4 placement, but the compatible laws give 50–75%. This is not evidence that more triple failures help: changing parity changes the probabilities of all associated states, including the ability to use two open depots together. It shows that no single failure statistic fixes coverage when reachability and throughput differ.

## Reproduction and boundary

`python3 -I -B replay.py | cmp - results.json && node verify.mjs | cmp - VERIFY.txt`. The pre-execution protocol digest was `f3a788b6c6272b7639b0c54c2510ada9dd8d811955babf484a9bcd21aff17c6f`. Independent formulas and concrete replicated-world counts checked all 810 placement-law-capacity rows across 25,920 constructed world/placement records, including all optimizer ties and all pairwise margins. The records are repeated representations of a finite probability law, not independent field observations.

Follow-up requires episode-level joint depot/route availability, handling throughput and usable decision-time notice, plus transport and setup costs before a real allocation recommendation. Do not infer outage probabilities, a depot location, real aid effects or funding labels from this experiment. No change to the standalone review package, frozen Track A or FY2025.
