# A matched review count does not make a streaming policy

**Implemented and independently reproduced, fictional.** The [historical funding screen](../../funding_rl/MATCHED_SCREEN_RESULTS.md) ranked complete annual rosters. This stress test isolates a different mechanism: irreversible admit/skip decisions made as cases appear, with no ability to retrieve skipped cases. It does not reuse the historical cases or estimate what would have happened to FEMA screening. See the [fixed protocol](PROTOCOL.md).

Each fictional roster has six independent events, three designated positives, a two-token budget, and 720 permutations. Numbers below are **sums across alternative orders of the same six events**, not counts of independent cases. Rank has future score access, while the real-label oracle is only a ceiling.

| Rule | High roster: reviews / hits / false | Shifted roster: reviews / hits / false |
|---|---:|---:|
| Greedy threshold 60 | 1,440 / 720 / 720 | 1,440 / 960 / 480 |
| High-only threshold 85 | 1,440 / 720 / 720 | 0 / 0 / 0 |
| Hold last token through arrival 4 | 1,440 / 720 / 720 | 1,296 / 864 / 432 |
| Rank full roster | 1,440 / 720 / 720 | 1,440 / 1,440 / 0 |
| Actual-label oracle | 1,440 / 1,440 / 0 | 1,440 / 1,440 / 0 |

On the high roster, greedy and reserve exactly match full-roster rank in **aggregate** and always spend both tokens. Yet reserve has more hits in 150 orders and fewer in another 150. Greedy has 120 wins and 120 losses. Thus common workload and aggregate recall still conceal paired outcomes; the future-score rank is not itself a per-stream upper bound on true hits.

On the shifted roster, no score meets 85. The reserve rule leaves a token unused in 144 orders and finds 96 fewer total hits than greedy, at 144 fewer reviews. Report both sides of this change. Greedy finds 264 positives summed over the 144 orders with the highest two scores arriving in the first half, versus 156 with both arriving in the last half. If the protocol allowed deferred review of already seen events, that would be a different decision problem.

Replay: `python3 replay.py > replayed.json && cmp summary.json replayed.json && node check.cjs`. Python generates permutations; Node reconstructs all ordinal permutations independently, checks every chosen sequence through two ledger digests, compares all workload/score cells and checks nonanticipation on identical score prefixes. No historical data, prospective operating-point claim or recommended thresholds. For a real streaming test, fix a review arrival/deadline clock, reveal scores only when available, record expired and deferred reviews, and evaluate one fixed policy on independent chronological episodes before comparing with end-of-window ranking.
