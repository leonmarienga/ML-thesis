# RQ2: Shared elevation error and flood-footprint uncertainty

## Assumptions

Six fictional, equal-area cells each have nominal water elevation minus terrain elevation in {-1,0,+1} depth units. A cell counts as wet if this nominal clearance plus a relative elevation error is strictly positive; equality does not count. Compare a common relative offset across all cells with independent cell offsets, each equiprobably −1, 0 or +1. Cell-level wet probabilities are identical under the two laws. The shared offset represents a mismatch between water and land references. If both surfaces shift by the same amount in the same direction, their difference is unchanged and this experiment does not apply. The fixture assumes no hydraulic interaction; “footprint” here is area count, not geometric connectivity.

## Exact results

Across all 729 clearance profiles and six footprint thresholds, expected flooded area was identical for the two laws on every profile, but threshold tails differed. For all six cells wet, the common law produced a higher chance in 64 profiles, tied in 665 and was never lower. For any wet cell, it was lower in 716, tied in 13 and never higher. At exactly zero nominal clearance in all cells, the common law gives a one-third chance of all six cells wet versus 1/729 under independent errors. Conversely, the chance of *at least one* wet cell is one-third versus 665/729. In both cases mean wet area is two of six cells. Shared error does not always increase exceedance; it can shift probability toward both extremes.

The output's tail-count triples list cases where the common-offset probability is lower, equal or higher. Counts over the grid do not describe frequencies in real catchments. These are deliberately constructed, equally weighted error values with perfect versus zero spatial correlation, not calibrated elevation error, hydraulic depth, bridge passability, affected people or relief need. A review or warning based on regional extent needs an explicit shared-error term or sensitivity bounds, not only cellwise confidence intervals. Field evaluation would need both surfaces' reference epochs, vertical transform and spatial-error evidence.

## Reproduce

Run `python3 replay.py > reproduced.json && diff -u results.json reproduced.json && node verify.js`. Python verifies 531,441 nominal-profile/independent-error combinations and 4,374 paired threshold summaries. Node independently weighs 28 nominal multisets and convolves marginal count polynomials; it checks all aggregate signs and the six closed-form zero-clearance cases. No external data or protected outcomes were accessed.
