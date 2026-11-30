# CNRFC archived operational ensemble: format and vintage gate

A distinct authentic acquisition route is usable: the California–Nevada River Forecast Center's [hourly HEFS archive download guide](https://www.cnrfc.noaa.gov/documentation/hourlyHefsCsvDownload.pdf) identifies an exact [Feather/Yuba example](https://www.cnrfc.noaa.gov/csv/2024100112_FeatherYuba_hefs_csv_hourly.zip), which returned a ZIP with the expected dated CSV. This documentation example was selected for format reconnaissance, not because of any observed flood or accuracy. No forecast values were converted or scored, and no FEMA records or reserved outcomes were queried.

| Field | Observed |
| --- | --- |
| Archive bytes and SHA-256 | 1,663,843; `faa156293221ddfcd926b9360a7445ace3b580f9bf37fd93192171bc71a517e1` |
| Nominal cycle and first valid timestamp | 2024-10-01 12:00:00 UTC |
| Object modification | 2024-10-01 14:38:39 UTC, 9,519 seconds after nominal cycle; the guide independently displays file time to minute precision |
| Data rows | 721 consecutive hourly timestamps, through 2024-10-31 12:00:00 UTC (both endpoints included) |
| Forecast point/variable codes | 51 point codes, 43 ensemble columns per code; no member-year labels in the two CSV header rows |
| Quantity trap | 39 QINE codes, 11 SQIN codes, one SSTG code (`YUBC1`); do not parse every column as a gauge-discharge prediction |

The [generic HEFS download page](https://www.cnrfc.noaa.gov/ensembleHourlyProductCSV.php) describes kcfs and a current member count, but neither overrides the dated file schema. CNRFC's [deterministic CSV code documentation](https://www.cnrfc.noaa.gov/deterministicHourlyProductCSV.php) distinguishes flow codes in kcfs from SSTG stage in feet. Its [Feather/Yuba definitions](https://www.cnrfc.noaa.gov/documentation/FeatherYuba_definitions.pdf) also distinguish local-contribution columns from full river flow. Use those as explicit checks, not assumptions that every historical ensemble point has the same observation target. Quarantine stage until directly matched on datum and unit; exclude reservoir inflow, local contribution, or adjusted quantities when using a USGS main-stem discharge target. Do not infer historical member years from column number or give members independent event weight. According to the [CNRFC technical description](https://www.cnrfc.noaa.gov/documentation/hefsAtCnrfc.pdf), these ensembles do not encompass all hydrologic uncertainty.

Neither nominal cycle nor file modification time proves when any user first received the forecast. Comparison at a genuine decision cutoff requires an independent archival posting clock or an explicitly documented conservative knowledge boundary. The separate [historical deterministic RVF guide](https://www.cnrfc.noaa.gov/verified_rvf.php) identifies actual forecast issuance in a graphical product, which also draws future observations for verification. Never treat those plotted observations as forecast inputs or use that graph to certify an independent ensemble receipt. The [USGS continuous-data guidance](https://water.code-pages.usgs.gov/dataRetrieval/articles/read_waterdata_functions.html) distinguishes sensing time, variable delivery latency, and modification; modern approved values may verify forecasts but do not prove a decision-time persistence input.

## Next experiment gate

Before viewing an evaluation outcome or comparing a model, predeclare genuinely separate prior floods and a roster of verified gauge-discharge points. Fix the forecasting quantity and threshold source, identical cutoff/lead and matched forecast cases. Confirm cohort chronology and avoid counting adjacent cycles or members as independent events. Use only plans and model/observation information demonstrably available at cutoff, or explicitly call the comparison an archive-availability diagnostic. Keep a purely climatological reference when observation receipt cannot be reconstructed. No downstream funding, allocation, deployment or prospective model claim is warranted by this metadata receipt.

Reproduce using the original provider URL (10/1/2024 12 UTC, not a latest endpoint); the script rejects changed ZIP bytes and reads only headers and UTC time keys for its result.

```bash
curl -fsS --max-filesize 3000000 -D archive.headers \
  'https://www.cnrfc.noaa.gov/csv/2024100112_FeatherYuba_hefs_csv_hourly.zip' -o archive.zip
python -I -S inspect_archive.py archive.zip archive.headers
```

The [parser receipt](receipt.json) and [retained HTTP fields](byte-receipt.headers) reproduce identically. The source body is referenced by hash, not repartitioned as a thesis data label.
