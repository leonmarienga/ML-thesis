# Locked NWM v3 open-loop pilot in the 2016 Louisiana flood

The [protocol](NWM_PILOT_PROTOCOL.md) was committed before score calculation at `9e174942d1ba2c32ad210f8e858805947c0308b4`. This is a purposive pair of connected gauges in one event, not an independent hazard sample. It compares an archived simulation forced with retrospective meteorology, without observed streamflow assimilation, to a 24-hour lag of historical gauge observations. Neither data retrieval nor the model's valid time demonstrates first decision-time availability.

| Gauge | Common hourly support | NWM MAE (m³/s) | Persistence MAE (m³/s) | NWM signed bias (m³/s) | Persistence signed bias (m³/s) | NWM sampled peak timing error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Denham Springs | 288/288 | 1,051.24 | 1,065.53 | −350.50 | −5.19 | 23 hours early |
| Olive Branch | 280/288 | 140.01 | 242.59 | −66.35 | +19.05 | 12 hours early |

The simulation's level MAE was lower at both gauges, by about 1.34% at Denham Springs and 42.29% at Olive Branch, but it was low on average and peaked early at both. Persistence's selected peak was 24 hours late in both cases. On exact common support, Denham's sampled gauge/model maxima were 7,532.28/7,353.35 m³/s and Olive's were 2,208.71/1,813.49 m³/s. These are **hourly sampled** peaks, not independent annual peak evidence. Do not interpret ordinary level MAE as better peak warning or humanitarian service.

![Hydrographs on common valid-time support](nwm-hydrograph.svg)

All scoring dates (10–21 August UTC) had common support. Olive Branch had 284 approved exact-hour observations in the scoring window; four were missing and the lag/complete-case gate excluded another four. Model data had no missing hours at either gauge. The two original [USGS continuous API](https://api.waterdata.usgs.gov/docs/ogcapi/migration/) responses contained 624 and 618 approved subdaily records, with off-hour records not rounded or interpolated. Denham had 53 exact-hour records carrying a revised flag in the full request (including the preceding lag day), which remain marked in the ledger. Use of approved revised data is retrospective observation validation, not reconstruction of the 2016 reporting clock. No other station, streamflow product, day range, or comparator was substituted.

## Provenance and reproducibility

The [official NOAA archive](https://registry.opendata.aws/nwm-archive/) published the authentic model output as retrospective. The evaluator checks exact station-to-reach provenance, the stored hour coordinate, model units and fill value, and packed Zstandard lengths. The [result receipt](pilot_results.json) contains hashes of the protocol, both USGS documents, crosswalk and the two NOAA chunks. The study uses NumPy 2.3.5 and zstandard 0.25.0.

1. From the repo study directory, extract `usgs_continuous_receipts.tar.gz` to restore the two exact public JSON inputs under `pilot/`. The first retrieval API timestamp is in the receipt and is not first availability of the observation. No API calls are needed if these receipts are present.
2. Fetch just `time/489` and `streamflow/489.65` from `https://noaa-nwm-retrospective-3-0-pds.s3.amazonaws.com/CONUS/zarr/chrtout.zarr/` into `pilot/time-489.zst` and `pilot/streamflow-489.65.zst`. The two objects are 729 and 6,401,032 bytes; require the expected hashes, not simply an HTTP success.
3. Run:

       python -I pilot_score.py . rebuilt
       python -I verify_pilot.py . rebuilt
       cmp hydrograph.csv rebuilt/hydrograph.csv
       cmp pilot_results.json rebuilt/pilot_results.json
       python plot_pilot.py rebuilt/hydrograph.csv rebuilt.svg

Both runs were byte-identical. The independent verifier used scalar packed array offsets rather than the scoring reader's NumPy indexing, and separately reconciled 576 time slots, 568 common rows, four MAE/bias pairs, and six sampled peaks. Figure gaps represent missing common rows, not zero discharge. No FY2025 outcome was accessed, no statistical improvement/generalization is asserted, and the frozen benchmark and manuscript packages did not change.
