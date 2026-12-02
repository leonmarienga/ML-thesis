# RQ2: Conserving rainfall does not preserve runoff potential

**Result.** In this invented threshold model, averaging the rain held gross precipitation fixed at **16 basin-average mm (64,000 m³)** in every case, yet reduced modeled potential excess from **6 mm to zero** under spatial concentration and from **12 mm to 4 mm** when concentrated rain fell on low-infiltration cells. With the same rainfall and capacity marginals but opposite alignment, averaging instead **created 4 mm** of potential excess from a resolved value of zero.

## Method and findings

Four equal-area cells received four one-hour rainfall fields. Every field had the same basin-average depth (4 mm each hour), and every cell got 16 mm over the event. Each cell-hour infiltrated up to its prescribed cap; rain above the cap was counted as local potential excess. There was no storage evolution or routing. The two alignment cases use the same alternating capacity fields and have identical hourly rainfall histograms and per-cell rainfall totals. Only the alignment of rain with low capacity changes.

| Predefined case | Resolved potential excess (mm) | Mean rain, local caps (mm) | Mean rain and caps (mm) | Mean-rain error vs resolved (mm) |
| --- | ---: | ---: | ---: | ---: |
| Uniform, excess-producing control | 4 | 4 | 4 | 0 |
| Uniform, subthreshold control | 0 | 0 | 0 | 0 |
| Alternating spatial concentration, uniform cap | 6 | 0 | 0 | −6 |
| Concentration aligned with low cap | 12 | 4 | 0 | −8 |
| Concentration aligned with high cap | 0 | 4 | 0 | +4 |

These are cumulative basin-average depths. In the concentration case the resolved ledger assigns 40,000 m³ to infiltration and 24,000 m³ to excess, while averaging moves all 64,000 m³ into infiltration. The heterogeneous cases lose 32,000 m³ or gain 16,000 m³ of estimated excess with rain-only averaging; the infiltration change exactly offsets each. **Water volume is conserved; the partition changes.** Coarsening both rain and capacity here cannot increase potential excess: taking the positive part of the mean difference is at most the mean of the local positive parts. That mathematical fact does not hold in the same direction for rain-only smoothing with spatially and temporally varying caps, as the two alignment cases show.

For the thesis, this is a reason to check footprint and interval alignment before turning basin-mean rainfall into a severity feature. It is distinct from the earlier reservoir transfer and constrained-release tests: the mechanism here lies upstream, in converting gross rainfall to potential effective inflow. There is no measured basin, real infiltration curve, gauged discharge, flood depth, timing of flood peaks, calibrated model, or conclusion about FEMA obligations or forecast skill. No stochastic uncertainty is estimated for a fixed arithmetic fixture.

## Replay and verification

Run from this folder with Python 3.12 and flock:

    sha256sum -c SHA256SUMS
    temp=$(mktemp -d)
    ./replay.sh "$temp/rebuilt"
    diff -r evidence "$temp/rebuilt"

The wrapper takes a task-local, nonblocking lock. The protocol hash is checked before any evaluation. Exact rational depth calculations are independently checked in integer cubic metres against the stated input pattern and separately derived per-hour volume oracle. Both runs produced byte-identical outputs. The ledger preserves all 240 treatment/cell-hour rows; the summary preserves all 15 case/treatment totals. No downloads, model fit or protected data were used.
