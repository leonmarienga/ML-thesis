# RQ5 missing scores: exact fictional completion bounds

The [proposed matched human-only versus hybrid study](../rq5_assignment_inference/REPORT.md) needs an analysis that distinguishes a missing submission from an observed score of zero. This fictional test verifies the arithmetic of a no-assumptions sensitivity bound. It uses three assigned pairs, each with one three-packet session per arm. It contains no observations from humans or live use of the simulator. The [protocol](PROTOCOL.md) and [fixture](FIXTURE.json) were fixed before calculation.

Let S_A and S_B be the sums of the observed scores in the hybrid and unaided arms, M_A and M_B counts of missing scores, and n=9 the planned scores per arm. The realized full-ledger mean difference is bounded by (S_A − S_B − M_B)/n and (S_A − S_B + M_A)/n. Every score is in [0,1], and both endpoints are attainable under that box alone by selecting opposite endpoints for the missing scores in each arm. Valid zeros stay observed. Do not use this relaxed box as a model of carryover or feasibility; verified constraints could narrow it.

| Fixture | Missing A/B scores | Complete pairs | Full-ledger difference bounds | Mean using complete pairs only | Zero-fill diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: |
| No missing | 0/0 | 3 | [7/90, 7/90] | 7/90 | 7/90 |
| One hybrid packet missing | 1/0 | 2 | [−1/90, 1/10] | 1/12 | −1/90 |
| One hybrid session missing | 3/0 | 2 | [−1/6, 1/6] | 0 | −1/6 |
| One packet per arm missing in different pairs | 1/1 | 1 | [−1/15, 7/45] | 7/30 | 2/45 |

A single missing hybrid packet allows either sign in this fixture even though the complete-pair mean stays positive. The last complete-pair mean even falls outside the full-ledger bounds: it averages a different population of realized pairs. Filling all missing scores with zero selects one completion and need not be a bound when both arms have missing scores. Report missing packets and sessions by assigned arm and predefine the contrast, feasibility scoring, withdrawal/deletion handling and prespecified sensitivity analysis. No attempt should be made to reconstruct a deleted participant score. The study must define, with approval, which planned records and denominators may lawfully be retained.

These are **descriptive completion bounds**, not confidence intervals, a randomization test, missingness estimates, causal effect identification, or evidence for human–AI advantage. In a real experiment, paired randomization analysis and uncertainty would have to respect the assigned units, the missingness plan and consent restrictions. AI-only is outside this fixture. No ethics approval, participants, deployment, FY2025 data, Track A change or manuscript package replacement.

Replay with standard-library Python: `python -I run.py | cmp RESULTS.csv`; `python -I verify.py`. The latter recomputes the contrast directly over all 15 endpoint completions across the four masks and checks the denominator and alternative diagnostics.
