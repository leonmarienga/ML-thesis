# Lyons 2013: the station key survived, the measurement system did not

**Disposition: authentic retrospective evidence, zero new decision-time peak records.** For St. Vrain Creek at Lyons (USGS 06724000; Colorado DWR SVCLYOCO), the flood cutoff, new installation, new rating, later indirect reconstruction and original availability are different facts. This is one flood episode and neither a FEMA label nor a measure of humanitarian need.

## Station and record chronology

| Evidence | What it supports | What it does not establish |
|---|---|---|
| [Colorado DWR, WY2013, station 06724000, location and equipment](https://hermes.cde.state.co.us/islandora/object/co%3A35738/datastream/OBJ/download/Stream_flow_data_for_Colorado__2013.pdf#page=64) | March 23, 2003 move crossed a diversion, from below to above it. In September 2013 the flood destroyed the station/control and a new temporary gauge was installed September 26 at a pedestrian bridge, 350 ft upstream. The new site set its own stage zero and had not been leveled when described. | A constant stage offset, common cross-section or equivalent stage thresholds across eras. The old and new ratings were not shared calibration. |
| [USGS SIR 2015–5119, fig. 13B and accompanying text](https://pubs.usgs.gov/sir/2015/5119/sir20155119.pdf#page=24) and the DWR narrative above | USGS describes a rise beginning about 8 p.m. September 11 with streamflow reporting stopped by 11 p.m.; DWR dates destruction to September 12, with no values after the flood through September 25 and partial, estimated days September 11 and 26. | The last received packet, precise destruction/receipt time, or a verified time-zone reconciliation. Sept 12–25 touches 14 calendar dates; it is not a measurement of 336 hours offline. The physical peak was not captured. |
| [DWR record, rating narrative and following daily table heading](https://hermes.cde.state.co.us/islandora/object/co%3A35738/datastream/OBJ/download/Stream_flow_data_for_Colorado__2013.pdf#page=64) | The tabular heading assigns rating 27 from September 13; the installation narrative says the new rating was applied September 26–30. The table start precedes the documented installation by 13 calendar days. | At a minimum, this discrepancy prevents reading the heading as a telemetry launch or evidence of observations during the gap. The narrative and actual observation availability must be checked separately; neither date is an original release timestamp. |
| [USGS station inventory](https://waterdata.usgs.gov/monitoring-location/USGS-06724000/) | Confirms the federal station key. The displayed archive range currently ends September 12, 2013. | A complete census of the state-operated replacement records, the replacement datum, or producer transmission clocks. |

A stable station identifier is not enough for joining even the same named river station. For stage the key should include cross-section/site epoch, vertical datum and measurement support. For discharge require the applicable rating and valid time; same units are necessary but not sufficient. Do not fill a damage-caused gap with zero, a carried-forward stage, a retrospective peak, a post-installation rating extrapolated backward, or a value from another site. Running a model on the remaining observed points alone also cannot establish its missed-peak performance. Source-reported times are retained as reported rather than normalized to fake UTC precision.

## Peak reconstruction versus observation

- The [August 2014 watershed evaluation](https://coloradohazardmapping.com/File/44f33e5a-d5a3-4006-a3bd-b793d488de5e#page=19) documents the changes from **19,600 to 23,000 ft³/s** in the January-to-July memo versions and uses **23,300 ft³/s** for frequency analysis. The report's **22,130 ft³/s** 10-day HEC-HMS result was calibrated against the same event's peak evidence, not an independent observational test.
- [USGS SIR 2015–5119, printed p. 17 and table 1–1 site 36](https://pubs.usgs.gov/sir/2015/5119/sir20155119.pdf) instead gives **23,800 ft³/s**, derived with FaSTMECH using right-bank high-water marks because left-bank marks might be affected by adjacent works. The estimate was assigned ±10% (arithmetic endpoints **21,420–26,180 ft³/s**), with table date September 12 or 13 and no reported peak stage. The assigned range is not a confidence interval. The fitted water-level residual is not independent forecast validation.

The four nominal reconstructions span **4,200 ft³/s**, not four independent labels or four independent methods. Whether underlying marks overlap is unresolved. The arithmetic fixture illustrates why a strict retrospective class would depend on version: at an illustrative **23,500 ft³/s**, only 1 of 4 nominal versions is at or above the cutoff, and the assigned USGS range straddles it. These thresholds are not site warnings, deployment recommendations or event frequencies.

Recommended thesis use: treat damage-related missingness as potentially severity-dependent, and keep a reconstructed-event appendix separate from real-time replay. If corroborating raw publication/receipt logs are later acquired, assess the contemporaneous pre-failure record under its original epoch. Use a versioned indirect magnitude as a retrospective sensitivity target only, not as training or scoring inputs for decision-time or exact crest performance. No funding data, cohort modifications, FY2025 outcomes, model fits or sealed release changes.

## Reproduce the recorded arithmetic

```sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py | cmp RESULTS.json -
node verify.mjs
```

The ledger is a hand-checked transcription of indexed primary-source text, not a download of raw hydrometric observations. The state PDF page-image retrieval did not succeed; no claim is made about visual/raw-file verification. The two offline implementations check dates, quantities and threshold arithmetic, not the source computations or first-public times.
