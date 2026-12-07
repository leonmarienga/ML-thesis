# Skagit stage check: two sampled rises, incomplete crest coverage

**Authentic selected positive control, not a warning skill estimate.** We used the frozen 13 November 00:00 to 19 November 00:00 UTC window at USGS 12200500 (MVEW1), with the prespecified padding. The [complete warning roster](../warning_recovery/REPORT.md) was verified at commit 328e853 before requesting river stage. The published crest was already known during case selection; it was not used as a stage-series input or an outcome for model evaluation.

All ten predeclared USGS partitions returned uncapped HTTP 200 responses. The 915 source rows belong to one local gauge-height series in feet. Removing seven exact boundary duplicates leaves 908 distinct returned timestamps across the padded period. Two approved rows, both on 16 November, were excluded because the qualifier was EQUIP. The remaining 906 approved unqualified values include **521** in the main window, of which **255** were on the 288-position half-hour grid (88.5%); 266 were off grid.

## Analytic comparisons at 28.0 ft

| Rise | Half-hour bracket, UTC | Native bracket, UTC | Native endpoint heights |
|---|---|---|---|
| 13 November | 12:30–13:00 | 12:45–13:00 | 27.99 → 28.02 ft |
| 15 November | 02:00–02:30 | 02:15–02:30 | 27.95 → 28.00 ft |

These are all upward brackets admitted by the fixed rules. The native archive also brackets one sampled fall in the main window (13 November, 22:00–22:15 UTC; 28.00 → 27.98 ft). Two resumes after observation gaps on 16 November were already above threshold and do **not** establish another onset or uninterrupted high water. The six grid runs count uninterrupted above-threshold **sample rows**, not six physical flood events. There was no interpolation, smoothing, or rule change after seeing results.

The highest admitted half-hour sample was **36.80 ft** (16 November 15:00 UTC), while retaining all admitted timestamps gives **36.87 ft** (14:35:01 UTC). Neither is a certified continuous or event crest. The half-hour grid misses 33 positions, including 30 consecutive positions on 16 November. Within the native archive, two gaps exceed 30 minutes: 4 hours between 15 November 23:45 and 16 November 03:45, and 9 hours 2 minutes between 16 November 04:15 and 13:17. The event-epoch gauge reference has not been independently certified, so the physical comparisons remain analytic, despite the 28.0-ft threshold stated in contemporaneous warning text. No operational warning join, authored lead or actual receipt was estimated.

## Verification and use

The [exact acquisition](USGS_EXACT.tar.xz) preserves all raw response bodies, headers, URLs and request receipts. Python decimal and independent Node integer arithmetic verified the exact source rows, duplicate handling, all 481 padded grid positions, off-grid values, excluded records, gaps and crossing brackets. The bundled archive rebuilt byte-for-byte twice. A deliberately changed source byte was rejected before outputs from the audit. No archived citation supplies a replacement value for a missing timestamp. No funding outcomes, human effectiveness, frozen Track A or FY2025 data used.

```sh
mkdir clean-stage
tar -xJf stage_result/USGS_EXACT.tar.xz -C clean-stage
sha256sum -c stage_result/SHA256SUMS
python -I -S -B stage_result/audit_stage.py clean-stage/stage_captures stage_result/STAGE_REQUESTS.json REQUEST_PLAN.tsv warning_recovery/CHECK.json grid.tsv off-grid.tsv | cmp - stage_result/STAGE_RESULT.json
node stage_result/verify_stage.cjs clean-stage/stage_captures stage_result/STAGE_REQUESTS.json stage_result/STAGE_RESULT.json grid.tsv warning_recovery/CHECK.json off-grid.tsv | cmp - stage_result/CHECK.json
xz -dc stage_result/STAGE_GRID.tsv.xz | cmp - grid.tsv
xz -dc stage_result/OFF_GRID.tsv.xz | cmp - off-grid.tsv
```
