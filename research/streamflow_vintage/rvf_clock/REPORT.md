# Saint Helena forecast-clock reconciliation: February 2024

**New source evidence:** the official NOAA/CNRFC Historical Graphical River Forecast archive distinguishes a nominal UTC selection bucket, a minute-level provider-labelled forecast posting time, and a later verification-graphic creation time. For the already studied February 4 noon-labelled cycle, the graphic reports posting at **16:05 UTC**, not 12:00 UTC. That narrows the timing question for this **graphical RVF product**, not for the previously scored HEFS or deterministic CSV objects.

| Fixed UTC archive query | Archive response | Forecast posted, provider label (UTC) | Verification graphic created (UTC) | HTTP object Last-Modified (UTC) |
|---|---|---|---|---|
| Feb 4, 06–12 | HTTP 200 but default placeholder | — | — | — |
| Feb 4, 12–18 | SHEC1 graphic | Feb 4, 16:05 | Feb 9, 21:54 | Feb 9, 21:54:38 |
| Feb 4, 18–00 | SHEC1 graphic | Feb 4, 21:18 | Feb 9, 21:50 | Feb 9, 21:50:27 |
| Feb 5, 12–18 | SHEC1 graphic | Feb 5, 17:02 | Feb 10, 21:51 | Feb 10, 21:51:31 |

The [NOAA archive selector](https://www.cnrfc.noaa.gov/histRVFinterface_loop.php) documents UTC buckets. The [provider guide](https://www.cnrfc.noaa.gov/verified_rvf.php) describes issuance and says the verification graphic includes observations after the forecast horizon begins. Three returned graphics clearly label the posting and creation times in PST (UTC−8). Their creation clocks are about five days after posting and agree to the minute with Last-Modified. Those later timestamps describe the graphic, not publication of the original forecast. The placeholder does not prove no bulletin existed, only that this request returned no forecast graphic. Use single-plot selection and match the station, requested date and bucket rather than treating a successful HTTP response or neighbor-navigation link as presence.

## Same-episode observation clock

At 12:00 UTC, the earlier [HADS audit](../hads_clock/REPORT.md) matched SHEC1 stage 4.30 ft, observed at 11:45 with WMO heading 11:48. Moving the research cutoff to the **provider-labelled graphical RVF** posting clock 16:05 gives a latest strictly earlier HADS heading of 16:04 (observation 16:00; **6.96 ft**). For the 21:18 posting label, strictly earlier chooses the 21:00 observation, **11.99 ft** (heading 21:04); allowing the same minute instead yields 21:15, **12.05 ft** (heading 21:18). The order within the same minute is unknown. February 5 is outside the preserved HADS observation-day sample. These are matching station/stage clock candidates from the same episode, not verified first public release, delivery to a user or operationally available observations. The HADS sample contains no discharge.

For the previously scored nominal +24/+48 target timestamps, relative to **this graphical product's** label these would be 19 h 55 min and 43 h 55 min after posting. Do not overwrite the previous CSV study's nominal lead times: no product identity/byte equivalence was established. The verification plots are not decision-time snapshots, no values were digitized or scored, and no stage/discharge conversion, model promotion, funding outcome, new independent event or forecast comparison is reported. Next new stage comparison would require numeric archived forecasts of the same station/datum, independent episodes and a locked rule for clock and receipt eligibility. Track A and FY2025 remained untouched.

## Evidence and replay

The four saved NOAA query responses (compressed unmodified HTML) and image HTTP headers are in `archive-evidence.tar.gz`, with exact original artifact hashes in `upstream-SHA256SUMS`. Header-only crops reproduce the display clocks without copying the plotted outcome curves. The full PNGs can be retrieved at the provider URLs listed in `receipt.json` and verified against the hashes. The dynamic form HTML may change on a later request; replay the preserved query bytes, not a replacement. Two OCR-based runs reproduced byte-identical results. UTC fields and all three posting/creation values were also checked directly against the three displayed headers; the independent HTTP seconds were not used to infer posting time.

```bash
set -o pipefail
sha256sum -c SHA256SUMS
tar -xzf archive-evidence.tar.gz
python -I -S audit.py ../hads_clock/receipt.json.gz | cmp - receipt.json
```

Replay uses CPython 3.12, ImageMagick `convert`, and Tesseract 5; no network, model fitting or embargoed datasets are needed.
