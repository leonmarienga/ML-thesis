# Paired rare-event screening at fixed review capacity

## Purpose and design

A rare-obligation warning is a queue for a limited number of reviews, not a dollar estimate. This synthetic audit tests how incomplete outcome verification affects a comparison of two fixed queues when some unverified episodes are selected by both. It complements the paired Brier audit: the estimands here are hits, precision and recall at a matched workload, not probability-score quality.

Use ten fictional, distinct episode slots; two known positives, two known negatives and six unresolved. The two fixed rankings, complete roster and observed-status fields are in the result. Review both queues at each capacity from one to ten. Hold rankings fixed and examine every inclusive interval for the unknown-positive count from zero through six. Count constraints are hypothetical, not estimates from a funding archive. No FY2025 data was read and no model fit, cutoff search, or real-funding inference was performed.

## Identification and check

For a budget k, an episode's signed membership is +1 if only A reviews it, −1 if only B reviews it and zero if both or neither review it. Conditional on exactly m unknown positives, add the m smallest or largest unknown signed memberships to the known hit difference. Precision difference divides this quantity by k. Recall difference divides by the shared total positive count (2 + m); take extrema across the allowed m separately for each metric. With an actual roster that might contain no positives, recall would be undefined in zero-positive completions and must not silently become zero. To verify, independently enumerate all 64 binary completions, count each queue's hits on each shared ledger, and calculate all fractions directly. Both methods matched in 280 budget-by-count-interval cases.

## Selected results with no constraint on the number of unknown positives

| Reviews per queue | Exact paired hits, A minus B | Naive subtraction of marginal hit ranges | Exact recall difference |
| ---: | ---: | ---: | ---: |
| 3 | [−1, +2] | [−1, +2] | [−1/3, +1/2] |
| 5 | [−2, +1] | [−3, +2] | [−2/3, +1/4] |
| 6 | [−1, +1] | [−3, +3] | [−1/3, +1/3] |
| 7 | [0, 0] | [−4, +4] | [0, 0] |

At budget five, known positives alone favor B by one hit, but A can still lead by one on a complete roster. At seven the selected episodes coincide, so a tie in capture, precision and recall is guaranteed despite uncertain absolute values and different ordering. Marginal subtraction gave a strictly wider hit range in 143 of 280 constructed checks; it can implicitly use incompatible labels for the same episode. If exactly two unresolved slots are positive, the budget-five hit range is unchanged but the recall range narrows to [−1/2, +1/4]; the denominator matters.

## Use and limits

Use shared assignments, one counted episode per screen, a review budget fixed for operational reasons before scoring, a locked target and date cutoff, and unresolved labels kept separate from negatives. Different review costs or utility for earlier ranks would require a different estimand. A fixed-roster identification range is neither a sampling interval nor a coverage guarantee; observational missingness, workload, and external validity remain untested. In particular, a guaranteed tie at seven is a property of these queues, not a recommendation to raise the review budget and not an improvement over the original classifiers.

Repeat with `python study.py > reproduced.json` and compare with `result.json` (standard library).
