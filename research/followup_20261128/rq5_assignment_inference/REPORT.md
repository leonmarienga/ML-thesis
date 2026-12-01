# RQ5: randomize and analyze at the session level

**Status:** Prospective methods and tested fictional arithmetic. Not a preregistered study, power calculation, estimate of human performance, field test, or authorization to recruit. Does not modify the existing review package.

## Design decision

For the effect of offering advice throughout a session, assign the **whole session**, or the participant if they attend more than once. A reasonable paper design uses matched pairs of distinct, independent participants exposed to the same scenario order and initial resources, with one randomly assigned to hybrid and one to human-only. Give both arms the same review opportunity and time; reveal advice only in hybrid. Fix the policy version before assignment. Retain each arm's own decisions and carried resources, and use an identical, arm-neutral scorer on each final plan. Compute one prespecified session summary with equal packet weights for a fixed set of packets. Compare by assignment, not by accepting or rejecting advice. If recruitment is too small for usable paired inference, keep the exercise descriptive or propose a larger design for approval.

Lock the packet set, eligibility, time limits, pairing variables, randomization procedure, score definition, direction of contrasts, multiplicity and missing-outcome strategy before accessing any participant results. Do not select only compliant or complete cases after assignment. Distinguish a missing outcome from an infeasible dispatch scored zero; if outcomes are missing, report attrition by assigned arm, and use prespecified sensitivity bounds on the bounded summary rather than treating missing dispatches as automatically infeasible. A valid sharp-null test on complete fictional records here does not solve informative missingness, dependence across units, or between-participant interference.

AI-only is a separate frozen rollout from the same initial state and scenario sequence, not another human session and not the recommendations logged on the hybrid budget. Report its matched benchmark scores by sequence. The exact assignment test below covers hybrid versus human-only only; it cannot establish an effect versus AI-only or license inference to other scenarios.

## Reproducible counterexample

Four fictional matched pairs, each with four outcome scores per session, use each session's equally weighted mean score scaled to [0,1]. Under a sharp null hold every session outcome fixed across assignment. The test statistic is the absolute mean within-pair contrast. Enumerate all 16 assignments allowed by the pair design, count ties in the tail, and independently check each exact result by assigning session indices directly. Then, solely as a falsification example, duplicate each observed pair contrast four times but pretend these copies have independent signs; the replay obtains that invalid tail by discrete convolution.

| Result | Correct assignment analysis | Invalid analysis of duplicated contrasts |
| --- | ---: | ---: |
| Assignment with all first-listed sessions assigned to hybrid (fictional score contrast +0.125) | two-sided p = 1/4 | pseudo-p = 11/8192 |
| Rejections at 0.05 over all 16 equally likely sharp-null assignments in this one fixture | 0/16 | 4/16 |

The smallest valid p in this fixture is 1/8. Even absent ties beyond sign reversal, four pairs permit no two-sided rejection at 0.05; six pairs are the first with enough assignments for such a rejection to be possible, not a recommendation of six pairs for adequate power. The invalid rejection count above is a counterexample, not an expected error rate for a real study. Increasing packets per person may stabilize a score but does not increase the number of independent assignments.

Run `python3 replay.py | cmp - receipt.json` in this directory. Only fixed fictional numbers and Python's standard library are used; no participant records, FEMA data, or FY2025 outcomes were used. Deployment and ethics approval remain separate.

## Checklist increment

- RQ5 assignment estimand, review-parity and independent automated trajectory: **drafted**.
- Exact matched-assignment demonstration and independent enumeration: **implemented and tested**.
- Ethics, supervisor agreement, feasible sample/precision plan, protocol registration and real sessions: **blocked pending separate approvals and scope**.
