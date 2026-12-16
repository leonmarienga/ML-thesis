# RQ4: Compare allocations on the same uncertain demand

## Question and design

Can two allocations have overlapping minimum-fill ranges even when one is better in every shared demand scenario? Consider two fictional zones, six interchangeable units, fixed integer shipments with at least one unit to each zone, immediate delivery, and positive integer demands from 2 through 8. Compare all ten unordered allocation pairs (oriented by increasing first-zone shipment) over all 784 pairs of nonempty inclusive demand intervals. Every point in a demand rectangle is considered feasible; there is no probability model. Allocation happens before demand is revealed. No empirical data, embargoed outcomes, training or field calibration are involved.

For shipments `s=(a,6-a)` and demand `d=(x,y)`, score `F(s,d)=min(1,a/x,(6-a)/y)`. The separate-envelope difference is `[min F(A)-max F(B), max F(A)-min F(B)]`. It permits A and B to encounter different demands. The paired contrast takes `[min_d(F(A,d)-F(B,d)), max_d(F(A,d)-F(B,d))]` on the same feasible demand vector. Each paired endpoint has a realized witness; the separate envelope contains the paired interval but need not be attainable. Compare common exogenous demand only; actual receipts and actions can still differ by plan.

## Results

- 7,840 interval–allocation pair cells and 70,560 state–pair evaluations.
- Pairing tightened at least one endpoint in 3,878 cells and established strict dominance in 686 cells where the separate range failed to establish it.
- Of the cells whose separate range included both strict signs, 630 lost at least one strict sign after pairing. These categories overlap; the counts should not be added. The grid cells share plans and overlapping demand sets, so these counts are diagnostics, not independent samples, statistical confidence or population rates.
- Example: A sends (4,2), B sends (5,1). Demand is 2 for zone one and 2–5 for zone two. Separate difference: −10 to +80 percentage points; paired difference: +20 to +50 points. The apparent possible loss is obtained by putting A in demand 5 and B in demand 2; it cannot occur under a common demand.

## Use and limits

For a same-scenario prototype comparison, show the paired score difference and its endpoint witnesses alongside each policy's standalone range, clearly labeling the assumed common demand set. If demand at delivery changes in response to an earlier policy, a common post-action demand should not be forced: the evaluator would instead need a shared exogenous scenario and explicit policy-specific transitions. Results establish neither a real relief gain nor a change in the review ZIP or any recommended allocation.

## Reproduce

From this directory, `python3 replay.py > reproduced.json && diff -u results.json reproduced.json && node verify.js`. Python enumerates each plan pair across the common rectangle. Node independently accumulates single-plan extrema and paired differences demand-state first, checking the counts, a concrete witness and the complete ordered result digest. Scores and differences are represented exactly in units of 1/840 of full minimum coverage.
