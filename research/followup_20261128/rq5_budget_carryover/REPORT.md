# Comparing sequential allocation arms: budget carryover and prior advice

**Status:** Methods clarification with a scripted counterexample. It does not change the delivered review edition, start participant work, verify a deployed Django implementation, or establish a human effect. The [prospective tabletop protocol](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/tabletop/PROTOCOL.md) remains a separate single-dispatch design.

## What a hybrid log can establish

In a repeated hybrid task, each block records an initial plan, advice, and a final plan. The final plan sets the budget carried into the next block. The first draft comes before within-session advice, but anticipation can still change it. Later drafts are **before the current recommendation**, not necessarily unexposed to advice: previous recommendations can influence both the person's reasoning and the opening resources. Summing the initial allocations therefore cannot recover a human-only session. The same applies to automated recommendations issued against a hybrid budget: they cannot simply be summed and called a standalone automated trajectory.

The initial-to-final difference measures revisions after advice on the same block and resource state. It does not isolate what advice caused. A second review without advice can also produce a change. Elicit override categories and decision and review time separately; define missing decisions and withdrawals before collection. Record resource state and recommendation versions for each action. In any future authorized implementation, verify the actual reveal order and finalization rule from source and fixture logs, not from the existence of named routes.

## A constructive example

Give two blocks a total budget of 10, with no additional releases, and score one point per unit in block 1 and two per unit in block 2. The hybrid log has drafts (4, 3), advice (7, 4), and final actions (6, 4). In the hybrid session advice is feasible in each block because opening resources are (10, 4). Concatenating advice would spend 11, and is infeasible as an independent trajectory. An automated policy capped by its own opening budget instead executes (7, 3). Both unexposed human policies (4, 4) and (4, 6) are feasible and compatible with the same observed hybrid log and an equal first draft of 4. Relative to their scores, the same hybrid score of 14 is either +2 or −2. Separately, when the first draft is 4 and final is 6, the local advice effect is +2 if matched unaided review would end at 4, but zero if it would end at 6. The log does not distinguish these counterfactuals. Run `python check.py | cmp - checks.json` with the Python standard library.

## Use the comparison that answers the question

| Question | Required contrast |
| --- | --- |
| Did the assisted person revise? | Initial and final within the same block; descriptive only. |
| Did advice add value beyond a second look? | Same interface, time, review opportunity and opening state; randomly offer advice or withhold it under a defined estimand. For a clean local comparison restrict discovery to first or independent reset scenarios, or explicitly account for randomized history. |
| Did the assisted regime improve full-session performance? | Assign distinct participant sessions to always-unexposed versus assisted regimes, with matched scenario and release distributions. Each arm carries its own realized budget. Compare by assignment at session level; report gates for feasibility, missingness, clustering and unit of analysis. |
| Did the combined regime beat automation? | Independently roll the frozen automated policy forward on the same sequence and release rules; score it on its own state. One deterministic replay is not an independent human participant. |

In [Baharmand, Comes and Lauras (2020), §5.4](https://doi.org/10.1016/j.ijdrr.2019.101455), both four-person groups saw the same Nepal facility-location alternatives, and only one received additional sensitivity/tipping-point information. Neither chose the highest-scored option. This supports explaining and logging departures, not a conclusion about advice efficacy, and their two-group exercise is not a powered estimate for this thesis.

Any participant comparison requires supervisor scope, written ethics/data handling determination, and separate approval before recruiting or running sessions with people. No participant data, live app, or FY2025 outcome was used.
