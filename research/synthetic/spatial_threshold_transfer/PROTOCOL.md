# RQ2 protocol: can mass-preserving rainfall averaging hide runoff potential?

Locked before running the fixture. This is a deterministic invented process test with no external data, fit, reservoir/routing state, field scoring or funding interpretation. It is distinct from the two earlier synthetic experiments that routed effective inflow or constrained predicted releases.

## Fixed design

Use four equal-area 1 km² cells and four one-hour intervals. Each entry is mm in one interval (numerically also mm/h over this interval). Let U = (4,4,4,4) in every row. Let A = (8,8,0,0) and B = (0,0,8,8); M = (A,B,A,B), N = (B,A,B,A). Let K alternate (2,2,8,8) and (8,8,2,2), starting with (2,2,8,8). Predefined trials, in order:

| ID | Rainfall | Infiltration cap |
| --- | --- | --- |
| uniform_active_control | U | constant 3 |
| uniform_subthreshold_control | U | constant 5 |
| alternating_concentration | M | constant 5 |
| aligned_with_low_capacity | M | K |
| aligned_with_high_capacity | N | K |

All five forcings have precisely 4 mm basin-average rain in every hour and 16 mm at every cell over the event. M and N have identical hourly spatial histograms and per-cell four-hour totals; with the same K, the alignment comparison changes only co-location/co-timing of rain and low infiltration capacity.

## Rules, endpoints and checks

Locally partition rain R into infiltration min(R,K) and potential immediate infiltration-excess Q=max(R−K,0). Capacity is given exogenously for each interval, not a storage state; no groundwater, initial abstractions, routing, lag, drainage adaptation, evapotranspiration or return flow. Excess is generated locally, not gauged discharge, ponding or inundation. No physical mass disappears: test closure of R=I+Q, nonnegativity and cap for every cell-hour and every comparison.

Compare (a) resolved local partition, (b) replace each hourly rain field with its spatial mean but keep K at each cell, and (c) replace both rain and cap by respective hourly spatial means. The primary contrast is signed event Q difference, basin-average mm, method (b) minus (a); secondary are method (c) minus (a), hourly Q, and whole-basin m³ using 1 mm over 1 km² = 1,000 m³. Record infiltration and verify that coarse averaging preserves gross hourly and event rainfall in every comparison. Positive control must generate equal nonzero Q under all representations; the uniform subthreshold control must produce zero; test aliasing by comparing the matched alternating and alignment cases. A loss of modeled runoff potential means a different partition into infiltration, not a mass-balance deficit.

Main evaluation uses exact rational arithmetic and emits all cell-hour rows. Independently verify raw fixtures, partitions, metrics, contrasts and control identities using separate integer-volume/cap-exceedance logic. Reproduce sealed files twice; no random seeds, tuning, post hoc additions, field claims or generalization uncertainty.
