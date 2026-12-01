## Appendix N Physical verification: terrain, time and observed quantities

### N.1 Controlled hydraulic comparison

Test 1 of the Environment Agency's [benchmark for 2D hydraulic models](https://assets.publishing.service.gov.uk/media/6033a943d3bf7f721f4b0d49/_SC120002_Benchmarking_2D_hydraulic_models_Report.pdf#page=28) supplies a flat-width domain in which the rising western boundary first fills and then disconnects a pond. A memoryless map made solely from the current boundary stage cannot retain the pond when the boundary returns to 9.7 m. The [reduced local-inertial strip](@REDUCED@) advances water storage and exchange explicitly. Its symmetric reduction uses the identical lateral transects of that constructed terrain; it is not a two-dimensional field simulator.

The locked comparison uses the reduced 10 m, 0.5 s run and a [published full-shallow-water LISFLOOD-FP 8.3 FV1 run](https://scott-jeffers.github.io/benchmark1d2d/tests/A2C-EA1.html). The [provenance and comparison record](@HYD@) verifies all 700 effective bed values, west forcing knots, nominal probe coordinates and all @PAIRS@ native minute/probe pairs. Coordinates on exact cell boundaries are ambiguous until a cell rule is defined. The public visualization used the western adjacent cells, while the native FV1 probes and the reduced run used the eastern cells. The native series, not the display plot, is the comparator.

**Table N1.** Exact-minute level differences between the reduced and independently published FV1 runs on the constructed EA Test 1 bed. Wet means saved depth at least 1 mm.

| Probe | First wet saved minute, reduced / FV1 | Joint-wet minutes | Level MAE (mm) | Largest level difference (mm), minute | Final reduced minus FV1 (mm) |
| --- | ---: | ---: | ---: | ---: | ---: |
@TABLE@

Both implementations retain water in the isolated pond, but endpoint agreement conceals differences during filling. First wet here means first saved minute above the common reporting threshold, not the exact physical arrival instant. The original reduced-model timing used a different reporting threshold and is not interchangeable. Neither code is ground truth; the two probes are within one test. These discrepancies cannot be assigned to a single numerical difference because the solvers differ in both equations and discretization. The comparison does not identify convergence, uncertainty in flood depths, physical transfer or field skill.

### N.2 Carlisle warning records and observed footprint

Three sources describe different parts of one event: Sheepmount precipitation and discharge, issued warnings for named areas, and the archive footprint of flooding. The [native warning-ledger check](@WARN@) found both severe issues at @ISSUE@ UK winter civil time (UTC). Relative to the joint investigation's *printed minute labels* for local threshold crossings, the nominal differences were @RICK@ in Rickerby and @CITY@ in the city area. The subtraction treats the printed minutes as zero seconds; it is not a measurement of the crossing second, public release or individual warning receipt. The city record reports @ENDS_OK@ successful contact endpoints of @ENDS_TOTAL@ across @CUSTOMERS@ registered customers. Endpoints are not unique people, and these counts do not identify recipients' actions. Two source descriptions of the Sheepmount peak also differ in height and time; neither is one of the warning areas' threshold observations.

The Environment Agency [survey-tagged Carlisle outline](@OUTLINE@) records a polygonal event footprint of about @AREA@ km², not water depth or the sequence of wetting and drying. The verified area covers the whole feature, not just the discovery box. Areas outside it are not established dry negatives; the geometry does not show road passability, damage or assistance received. These three sources increase coverage of Desmond without adding another independent disaster to a test set.

### N.3 A rejected rainfall and discharge pairing

The [Beryl and Mad River verification](@BERYL@) matched the native HRRR cumulative windows and the Stage IV analysis to 10 July 2024 12:00 UTC through 11 July 12:00 UTC. The USGS series had @FLOW@ retrospectively approved, unqualified top-hour anchors. The Stage IV header's missing-statistical-input field contained @FIELD@ rather than zero, so the frozen completeness rule was not met. That field does not count missing map cells, and its interpretation in this product was not confirmed. No rainfall value was used for a forecast comparison, and no rain-to-runoff model was evaluated. The archive also does not establish when forecasters or decision-makers first had access. The record is kept as a documented exclusion rather than broadening the rule after admission failed.
