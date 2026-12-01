# Same-station Desmond test: observed rainfall helped, but peak magnitude error remained large

**Status:** tested and numerically independently reproduced with authentic archival inputs at one station. This is a rainfall-forced **retrospective response reconstruction** with daily resets, not an operational forecast or evidence of real-time availability. It does not validate synthetic transfer, disaster funding or aid demand. No FY2025 outcomes were used.

## Protocol and data

The [locked protocol](PROTOCOL.md) uses the exact 76007 Eden at Sheepmount [station intake](../camels_gb_desmond/REPORT.md). The [provider paper, §3.2 and Table 3](https://essd.copernicus.org/articles/18/4345/2026/essd-18-4345-2026.html#section3) specifies UTC, ending-hour precipitation totals and averaged discharge. Both are in matching depth units for modeling: hourly rain as mm accumulated in a one-hour slot and specific discharge in mm/h. Raw discharge flags were required to be zero, not interpreted as rating-curve certainty. A day with incomplete data or nonzero flag was excluded from all models.

The fixed model carries the previous prediction forward with a learned geometric factor and adds a positive rain input. Parameters minimize training MAE over the small locked grid. All models use the same observed midnight archived flow and no subsequent flow during that day's 23 predictions. The rain-conditioned models use **observed future rainfall over that day**, unavailable as such at midnight. The comparison quantifies retrospective value of observed forcing against simple controls, not forecast lead skill. Training parameter file was produced before scoring; 299 of 360 eligible-calendar training dates passed the shared data gate. The recession and both rainy fits picked carryover coefficient 0.99; rain fractions were 0.7 (CEH-GEAR) and 0.6 (GRaD-GB). The 2011 dates were unused.

## Results

All units below are mean absolute trajectory error (mm/h). Winter comparisons are separate calendar groupings at the **same station**. Do not count calendar days or the five Desmond anchors as independent storms.

| Evaluation subset | Complete days / expected | Persistence | Dry recession | CEH-GEAR forcing | GRaD-GB forcing |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2012 winter months | 89/90 | 0.04286 | 0.04034 | 0.03590 | 0.03635 |
| 2013 winter months | 88/90 | 0.05206 | 0.04811 | 0.04519 | 0.04467 |
| 2014 winter months | 88/90 | 0.04965 | 0.04705 | 0.04092 | 0.04135 |
| Desmond, 4–8 December 2015 | 5/5 | 0.39423 | 0.38512 | 0.31071 | 0.32667 |

Both rain-product models beat recession on aggregate in every listed subset. For Desmond, CEH-GEAR reduced mean trajectory error by 19.3% and GRaD-GB by 15.2% against recession, but each beat recession on only three of the five days. Peak-hour absolute error over the five daily trajectories averaged 11.2 hours for recession, 6.6 for CEH-GEAR and 6.8 for GRaD-GB; this includes tie-to-earliest behavior for flat persistence and boundary maxima. On 5 December the rainy models found the same within-day peak hour as the archive (23:00 UTC, last scored slot), yet their absolute peak magnitude errors remained **1.284 and 1.405 mm/h**. A boundary hit is not proof of native peak timing, and the independent flood-report peak is not a 60-minute mean. The full day-by-model ledger preserves the failures.

This one station, known major event, post-event forcing and simple model family cannot establish statistical generalization to new catchments. The strongest defensible result is an observed-forcing diagnostic showing that aggregate improvement and substantial event peak magnitude error coexist. No operational predictor was promoted. Next test separate catchments and storm groups with independent rating and baseline checks. A decision-time claim would additionally require genuinely archived forecasts, receipt cutoff and contemporaneous observations, rather than the products used here.

## Verification

Use CPython 3.12.14 and NumPy 2.3.5 as tested, and obtain the exact file per the station intake. Rebuild in a new directory because the trainer refuses to overwrite the fit receipt:

```sh
sha256sum -c protocol.sha256
python -I run.py fit /path/to/station.csv
sha256sum -c fit.sha256
python -I run.py score /path/to/station.csv > scores.csv
gzip -dc scores.csv.gz | cmp - scores.csv
python -I verify.py /path/to/station.csv | cmp - summary.json
```

Independent parsing, explicit recursive fitting, separate scoring and aggregation matched all 1,080 day-by-model rows (largest rounded metric difference 5e-13). Separate fresh execution reproduced the fit, counts and scores byte-for-byte. Raw archive bytes remain downloadable; not redistributed here. This result is separate from the delivered supervisor-review ZIP.

**Data attribution:** [Coxon et al. (2025), CAMELS-GB v2, NERC EDS EIDC](https://doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955), Open Government Licence. Contains data supplied by UK Centre for Ecology & Hydrology, British Geological Survey, Environment Agency, Natural Resources Wales and Scottish Environmental Protection Agency.
