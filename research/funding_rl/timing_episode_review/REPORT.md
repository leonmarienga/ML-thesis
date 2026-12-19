# Catastrophic funding screens: declaration alerts versus episode coverage

**Exploratory archived interpretation, not independent validation.** This audit holds the [matched declaration-alert policy](../timing_equal_review_budget/REPORT.md) fixed (top ceil(10%) by fiscal year; ties by declaration ID). No refit, changed threshold, changed quota, or comparison based on a live queue. It asks whether alerting on a lower-dollar declaration belonging to an episode with a high-obligation sibling should count as finding the episode.

The frozen metadata, T0 action-date proxy, and +72-hour proxy share 376 FY2019–24 declarations in 325 archived groups. Of 13 declarations with obligations of at least $50M, there are 11 groups with at least one such declaration. An episode is positive if **any** member has an archived target ≥$50M; do not sum obligations across declarations. Grouping is retrospective, not certified as information available when a review decision is made.

| Inputs | Positive declarations / 13 | Distinct episodes reviewed / 325 | Positive episodes: any member alerted / 11 | Positive episodes: ≥1 positive member alerted / 11 | Negative episodes reviewed |
|---|---:|---:|---:|---:|---:|
| Metadata | 11 | 31 | 10 | 9 | 21 |
| T0 action-date proxy | 11 | 30 | 10 | 9 | 20 |
| +72 h action-date proxy | 13 | 33 | 11 | 11 | 22 |

Each arm used 40 declaration alerts, not 40 unique episodes. Relative to either early arm, the later arm added two positive episodes under the direct definition (no early-only positive episodes), but added only one under the broader any-member definition. Thus one of the two later direct catches belonged to an episode already touched by an early alert on a lower-dollar member. The aggregate result does not establish whether a review of that early alert would have recognized its high-obligation sibling. Across all alerts, 6, 7 and 3 lower-dollar declarations respectively belonged to episodes with a positive sibling; this is not an estimate of wasted review. All three arms had the same count under the stricter requirement that **every** positive member of a covered episode be alerted as under the direct definition. Relative to metadata, the later arm touched two more distinct episodes, including one more negative episode. Episode review effort is not measured simply by declaration count or unique episode count.

### Manuscript interpretation

Report 11/13 and 13/13 as declaration results at equal retrospective declaration workload, not as interchangeable episode recall. Report 9/11 and 11/11 if “finding an episode” requires surfacing a high-obligation declaration, versus 10/11 and 11/11 if an alert on any member suffices. A later ranking benefit could still be useful, but archived groups, non-authenticated action-date proxies, and a reused cohort cannot substantiate operational detection, a calibrated 80% recall claim, or superiority on an unseen episode. A future comparison should preregister the unit reviewed, the episode linkage information available at decision time, shared review capacity, and which credit rule applies.

### Reproduce

Use only the [pinned timing ledger](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/follow_up/results/timing/decision_time_matched_predictions.csv) at frozen Track A; require Git blob `071392b8d0d902751b5ee2513a0e080bb5379f14`. Run `python -I -S verify.py archive.csv > reproduced.json`, compare with [result.json](result.json), then run `node verify_independent.mjs archive.csv reproduced.json`. Python sorts each year and aggregates with sets; the JavaScript check independently counts outrankers and recomputes the case and group quantities. No row-level data or group IDs are added, no FY2025 outcome was accessed, and no model was promoted.
