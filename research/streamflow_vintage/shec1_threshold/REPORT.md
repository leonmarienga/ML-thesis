# Saint Helena: complete stage windows are not a flood-warning validation

**Implemented, executed and independently checked.** The archive permits a same-station, retrospective discrete stage-window comparison. It does not support threshold timing error or early-warning skill in the five paired issues examined. All 20 paired rows are negative at the chosen thresholds, even with complete samples.

## Data, clocks and admission

The [analysis protocol](PROTOCOL.md) retains all five archived February 4–5, 2024 Russian/Napa RVFRN text issues with explicit SHEC1 hourly forecast stage in feet. The [existing numerical archive](../rvf_bulletin/REPORT.md) supplies issue identity, provider creation, display, WMO heading and forecast-valid clocks. The heading anchors the calculation; it does not attest first dissemination or receipt. The [CNRFC station display](https://www.cnrfc.noaa.gov/obsRiver_hc.php?id=SHEC1) supplies the current 16 ft action/monitor and 18 ft minor flood reference levels. This does not certify historic operational threshold adoption. [USGS station 11456000](https://waterdata.usgs.gov/monitoring-location/USGS-11456000/) supplies the local gage-height series (00065, instantaneous); the two exact public API queries and HTTP receipts are here. We use approved values as retrospective references, not archived decision-time inputs. In particular, the primary 2024 observations report later record modification dates. The [datum witness](../shec1_datum/REPORT.md) does not certify archived forecast datum or an offset correction. No correction or stage–discharge conversion is applied.

## The paired 2024 witness

Every issue contributes six hourly forecasts and 24 quarter-hour observations strictly after the WMO minute and within six hours; all twelve-hour windows have 12 and 48. There are **zero sampled at-or-above events** at either reference level in either series in any paired row. The largest sampled forecast within the reported windows is 12.9 ft and the largest sampled observation is 14.07 ft. These are maxima on distinct sampling grids, not paired peak calibration errors. All five issues overlap one previously examined storm. The repeated zero-positive agreement cannot estimate alert sensitivity, threshold arrival error or field decision lead. It cannot rule out an unsampled excursion, or say no flood occurred elsewhere.

A separate [positive observation-path witness](POSITIVE_CONTROL_PLAN.md), deliberately chosen from the CNRFC published January 9, 2023 peak table, verifies that the approved same-series workflow can bracket a sampled event. Across 145 complete quarter-hour samples, stage first reached or exceeded 16 ft at **16:00 UTC (16.28 ft)**, after a below-threshold sample at **15:45 UTC (15.93 ft)**. Peak 16.71 ft; no sample reached 18 ft. The two observations bound the transition between those samples, not the first physical crossing exactly. The separately selected positive witness has no forecast paired to it; it does not add a positive or independent validation case to the 2024 evaluation.

## Reproduction and next scientific gate

Two raw responses are retained losslessly in `usgs.json.gz` and `control.json.gz`. Their uncompressed SHA-256 values and the exact predecessor archive identities are checked by the replay. Use the exact repository inputs, not a fresh request. The independent Node check reconstructs cadence slots and stage in hundredths of feet, independently validating all paired rows and the positive witness. The clean replay reproduces every result byte.

```bash
sha256sum -c SHA256SUMS
python -B -I -S audit.py ../rvf_bulletin | cmp - timings.csv
python -B -I -S control.py | cmp - control.txt
node verify.cjs ../rvf_bulletin | cmp - CHECK.txt
```

The next operational test requires a locked incident selection before inspecting forecast errors, multiple physically independent episodes with positive and negative matched windows, forecast datum and threshold-epoch comparability, and evidence of timestamped release/receipt for both forecast and baseline. An observed 16 ft exceedance is not itself a record of a warning or a humanitarian outcome. No promotion, no model retraining, and no read of any reserved FY2025 funding outcome, Track A outcome, participant or impact record.
