# Synthetic route notice timing and vehicle eligibility

This fiction-only stress test used [the protocol locked before generation](https://github.com/leonmarienga/ML-thesis/blob/315f89dcfb792d63dd52b6abe35f3127b7a62bc5/research/notice_vintage_grid/PROTOCOL.md). The I-40 case motivates preserving the distinction between plans, actual state and observed reports. It does not supply transition probabilities, loads or real dispatch outcomes. The complete factorial is 72 equally weighted worlds and 576 slots per rule: 144 latent eligible, 432 ineligible. Slots within worlds are not independent empirical observations.

| Rule | False dispatches / 432 ineligible | Missed opportunities / 144 eligible |
| --- | ---: | ---: |
| Plan-binary | 200 (46.30%) | 12 (8.33%) |
| Plan-class | 34 (7.87%) | 12 (8.33%) |
| Report-class | 18 (4.17%) | 36 (25.00%) |
| Fresh-report-class | 18 (4.17%) | 90 (62.50%) |
| Oracle, unavailable to decision rules | 0 | 0 |

1. For the same plan rule, class-aware handling removes 166 false wide-load dispatches without changing eligible misses. Wide loads are ineligible throughout this particular fixture by construction; the number is not an empirical policy effect.
2. For standard-only policies, requiring a received report rather than admitting the plan reduces false dispatches by 16 but adds 24 eligible misses. Correct clocks do not make delayed reports current. Report-class matches oracle under immediate reports, but gives 18 false dispatches and 36 misses in the two-day lag cell.
3. The one-day age cap did not remove those 18 false dispatches and added 54 misses. In the short reopening and two-day lag cell, the opening report reaches the policy at or after actual reclosure while the reclosure report is still pending. The open report therefore appears fresh when the road is already closed. Longer open episodes lose valid opportunities after the age cap because no refresh messages were assumed.

The one-day cap is **not supported in this design**, and report-class is not dominant. No claim about real throughput, economic loss, dispatch, service or user behavior. Do not generalize from equal scenario weights. An empirical follow-up would need date and time bounds for verified notices, exact vehicle/access observations and a separately locked cohort. No FY2025 outcomes or funding files were read.

## Verify

Run in this directory with stock Python 3:

```sh
python -I run_grid.py > rebuilt.csv
gzip -dc ledger.csv.gz | cmp - rebuilt.csv
python -I verify_grid.py rebuilt.csv > rebuilt.json
cmp rebuilt.json summary.json
```

Two deterministic repetitions matched. The independent verifier creates a separate time-indexed physical state and received notice log, reconciles 576 unique rows and all five rule columns, and checks both decompositions: dispatch = true + false, eligible = true + missed. It independently requires zero-delay report-class to equal oracle and no class-aware wide-load dispatches. The first implementation run halted at a wrongly formatted source hash (Git blob versus SHA-256) before generating any outcome; corrected to the raw file SHA-256, without editing the locked protocol.
