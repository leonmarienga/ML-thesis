## Appendix M Rainfall response and early-action implementation evidence

These experiments and records extend RQ2, RQ4 and the design of RQ5. They use distinct data and endpoints. None is evidence of independent skill for funding prediction or of an AI-assisted effect on people.

### M.1 Observed-rainfall response at one gauge

The [pinned station study](@DES@REPORT.md) fixes 76007 Eden at Sheepmount in CAMELS-GB v2. It fits a geometric recession and two rainfall-forced candidates on the same 299 complete winter training days, leaving 2011 unused. Each evaluation day starts with the midnight archived discharge and produces 23 predictions without updating from later flow; the rainfall inputs, however, were subsequently observed. The fitted rule carries last predicted flow with coefficient 0.99 and adds a rainfall term. Its rain coefficient is separately calibrated for each input product. It is not a forecast using information available at midnight.

**Table M1.** Mean trajectory absolute error in mm/h by same-station evaluation group. All methods use the same complete days. The five Desmond trajectories are one named storm, not five independent events.

| Group | Complete / designated days | Persistence | Dry recession | CEH-GEAR | GRaD-GB |
| --- | ---: | ---: | ---: | ---: | ---: |
@M1@

Both rainfall inputs improve average errors against dry recession in these date groups. For Desmond, either wins only three of the five days. On 5 December they find the correct hour within the evaluated day (the last hour) while still misestimating peak magnitude. This boundary agreement cannot identify the native flood-peak time. An archived discharge quality flag is not proof of an accurate high-flow rating. The [score ledger and independent numeric check](@DES@summary.json) reproduce the 1,080 date-by-model rows from the exact archive. It is not an independent catchment test. Contains data supplied by UK Centre for Ecology & Hydrology, British Geological Survey, Environment Agency, Natural Resources Wales and Scottish Environmental Protection Agency.

### M.2 Why forcing and water-balance assumptions matter

In the [synthetic coefficient-transfer test](@TR@REPORT.md), an adaptive training-only switch rejected severe linear mismatch but accepted harmful transfer in three of eight repetitions with four locally labeled nonlinear episodes. The positive control shares the training simulator's mechanism. Neither finding validates transfer to real catchments. The [second fictional experiment](@CO@REPORT.md) instead tests positive release and an observable storage budget. It compares two constrained release fits and a sequential projection of ridge forecasts against ordinary ridge and source-centered ridge. The truth mechanisms include a positive control, saturating release, two distinct stores, and inflow omitted from predictor inputs. Each cell contains ten differently seeded repeats, with 48 held episodes per repeat.

**Table M2.** Mean trajectory error in normalized water units. The bound applies to any predictor required to stay within the observable budget; it is not an error estimate for an actual catchment.

| Mechanism | Forcing | Local ridge | Projected ridge | Fixed prior | Constrained linear | Constrained storage | Budget lower bound |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
@M2@

For any trajectory constrained to release at most the measurable starting stock plus incoming water, the mean absolute error is at least the amount by which total true flow exceeds that supply, divided by the number of steps (or zero if it does not exceed it). This is a conditional algebraic bound, not field uncertainty. In the shifted unmetered regime even the lower-error prior exceeded the observable budget in all 480 episodes. The intended implication is to check the physical inputs and mechanism, not to remove physical constraints universally.

### M.3 A trigger can authorize action without making it feasible

The [Salima documentary case and exact accounting check](@SAL@REPORT.md) separates the written trigger and its reported satisfaction from choosing a location and delivering an intervention. The January notice describes Salima's local saturation as a reason for priority among severe-risk districts. The later operational report describes water-level trends, gives a different trigger-date label (7 January rather than 5), and reports that the 1,000-household cash plan reached zero. Time, unfinished readiness, registration and provider-deposit requirements constrained implementation. The case does not identify an exact forecast receipt, causal effect, or a comparable independent flood outcome. The proposed decision trace should preserve these fields, including genuine unknowns, rather than marking a district simply approved or overridden.
