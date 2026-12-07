# Cedar Rapids fixed quarter: no sampled 12-foot exceedance, including quarter-hour readings

**Authentic cross-office negative control, not an estimate of warning performance.** January–March 2022 and USGS station **05464500** were fixed before outcomes. The [separate IEM warning roster](../warning_result/REPORT.md) was frozen at `ffe5006` before any stage retrieval. These are a separate gauge, basin and warning office from the Nashville control, not a geographically representative or statistically independent disaster sample.

All 14 USGS partitions passed caps and source checks. Of 9,013 returned rows, 13 exact boundary duplicates were removed; the remaining 9,000 values are approved, unqualified local gauge heights in feet from series `dce20396189a49b5aa1c3b0cc6e76899`. In the outcome quarter, **4,308 of 4,320** fixed half-hour positions are usable (99.72%). The 12 missing positions form two runs of six spanning January 2–3 UTC; they were not imputed. The **4,307 approved off-grid observations** are all at quarter-hour positions between the half-hour ticks. Combined, 8,615 of 8,640 expected quarter-hour positions are observed (99.71%).

The highest half-hour sample is 5.38 ft, first occurring at 07:00 UTC on March 26. Retaining the off-grid observations raises the highest sampled stage to **5.39 ft at 07:15 UTC**. No admitted sample reached the fixed analytic 12.0-ft level, in either the quarter or the padding. This guards against missing a *recorded* peak by looking only at the half-hour grid, not against in-gap or sub-cadence exceedances. No event boundary or crossing time was inferred.

The 28 IEM queries produced no flood product members. This result does not independently establish what was issued, available, received, or acted on. The 12-ft preselected analytic level comes from a current forecast-point register; **the applicability of the historical warning category and gauge datum in 2022 is not certified**. No warning skill, false-alarm rate, field effectiveness, FEMA obligation or humanitarian effect was estimated. Both fixed quarters (Nashville and Cedar Rapids) are negative controls; another negative cohort alone would not demonstrate warning sensitivity.

## Rebuild

The [exact USGS responses](USGS_EXACT.tar.xz) retain the bodies, headers and request URLs. This archive rebuilt byte-for-byte twice. Python used decimal height arithmetic; Node independently compared the source identity, integer heights, all 4,513 padded half-hour rows, all off-grid rows, peak/count summaries, gap runs and analytic comparison. A changed one-byte input failed before output. In the study directory:

```sh
mkdir clean-stage
tar -xJf stage_result/USGS_EXACT.tar.xz -C clean-stage
python -B -S stage_audit.py clean-stage/stage_captures stage_result/STAGE_REQUESTS.json REQUEST_PLAN.tsv warning_result/WARNING_CHECK.json grid.tsv off-grid.tsv | cmp - stage_result/STAGE_RESULT.json
xz -dc stage_result/STAGE_GRID.tsv.xz | cmp - grid.tsv
xz -dc stage_result/OFF_GRID.tsv.xz | cmp - off-grid.tsv
node verify_stage.cjs clean-stage/stage_captures stage_result/STAGE_REQUESTS.json stage_result/STAGE_RESULT.json grid.tsv warning_result/WARNING_CHECK.json off-grid.tsv | cmp - stage_result/INDEPENDENT_CHECK.json
```

Frozen Track A, the FY2025 embargo and the supervisor-review archives remain unchanged.
