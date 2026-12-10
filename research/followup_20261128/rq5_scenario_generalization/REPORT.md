# RQ5: more participant sessions cannot replace more disaster scenarios

The earlier [fictional assignment audit](../../followup_20261128/rq5_assignment_inference/REPORT.md) addressed treating tasks inside a participant session as independently randomized. This follow-up shows a different limit: even if participant pairs are independent, reusing the same sampled disaster scenario leaves scenario uncertainty shared. It is an exact fictional design sensitivity, separate from the fixed descriptive AI-only comparator. The [protocol](PROTOCOL.md) preceded execution (SHA-256 `38167615788cd2d8dfcda3bed7f652727427b355235f9fc05cfb061e9da95701`).

A hypothetical matched pair's hybrid-minus-human-only difference equals a scenario effect (+12 or −6 percentage points, each equally likely) plus an independent pair effect (±4 points, equally likely). There are N independent matched pairs, with N/m pairs per independently sampled scenario. Matching equalizes weights by construction, not by analysis after sampling. The average effect over new scenarios and pairs is +3 points; that is distinct from the average over the fixed scenarios selected for a study.

| Independent participant pairs | Independently sampled scenarios | Chance the estimate is zero or negative | Smallest radius around +3 containing at least 95% of simulated probability |
| ---: | ---: | ---: | ---: |
| 8 | 1 | 50.00% | 11.000 pp |
| 64 | 1 | 50.00% | 9.875 pp |
| 64 | 2 | 25.00% | 9.625 pp |
| 64 | 4 | 31.23% | 9.125 pp |
| 64 | 8 | 16.29% | 6.500 pp |
| 64 | 64 | 0.76% | 2.406 pp |

The exact variance is 81/m + 16/N in this heterogeneous world. With a single scenario, increasing from eight to 64 pairs reduces only the second term; the sign still depends entirely on the chosen scenario. The variance falls as m increases, but the threshold probability need not fall at every step; the discrete mixtures with two and four scenarios put different mass on the negative side of zero. With identical +3-point effects by scenario (the prespecified homogeneous control), N=64 with one scenario instead has variance 0.25 squared percentage points, zero nonpositive estimates under this law and a 1.000-point radius. The table's radius is a property of a specified generating distribution, not a data-derived confidence interval, sample-size recommendation or evidence of actual treatment benefit.

**Design implication.** Before any approved human study, distinguish testing the named fictional scenarios from generalizing to an explicit population of disaster situations. For the latter, plan independent scenario sampling or justified strata, preserve scenario identifiers, and account for both participant and scenario variability. Replaying a packet or adding many participants to one scenario does not add independent disasters. If the actual study uses repeated responses within a person, the independent-pairs assumption here is not met. Keep advice exposure isolated and the AI-only comparator on its own fixed trajectory. No recruitment, real outcomes, institutional approval or software deployment. Prior releases, Track A and protected FY2025 outcomes remain unchanged.

**Replay:** `python -I run.py | cmp - RESULTS.csv` and `python -I verify.py`. Binomial weights, an independent finite-state convolution and the analytic variance agree across 38 design cells. The verifier checks the radius is minimal and rejects an altered probability; results replay byte-identically.
