# Washita ’92: quarter-hour support and daily-boundary sensitivity

**Disposition:** Approve observed subdaily discharge for retrospective development at these two sites and this short window. Do not admit a forecast, a synchronized rainfall-runoff comparison, a flash flood classification, or actual decision-time evidence.

Source: USGS [Continuous Values collection](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous) and two bounded requests, [Cement 07327447](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?f=json&monitoring_location_id=USGS-07327447&parameter_code=00060&datetime=1992-06-05T00%3A00%3A00Z%2F1992-06-08T00%3A00%3A00Z&limit=400) and [East of Ninnekah 07327550](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?f=json&monitoring_location_id=USGS-07327550&parameter_code=00060&datetime=1992-06-05T00%3A00%3A00Z%2F1992-06-08T00%3A00%3A00Z&limit=400). June 5–8 UTC surrounds the June 6 maximum daily mean already examined in the [daily archive crosswalk](../washita92_crosswalk/REPORT.md). This is therefore a targeted, previously examined episode, not a held-out forecast test.

Both responses include the end timestamp, no continuation page, a single series, statistic 00011, Approved status, no qualifiers, and cubic feet per second. Cement series ID `62008099f3fa47b188a5dcee680eec48`, last modified 2025-08-20T09:03:38.266995Z; East of Ninnekah `eac24d1ab2a14d7aaf97ca0e8c5fcb9b`, last modified 2025-08-18T17:33:39.340517Z. These timestamps refer to archive modifications, not original release.

| Site | Available of 289 expected samples | Observed window maximum | June 6 daily mean in separate archive |
|---|---:|---|---:|
| Cement | 289 | 710 cfs at 09:00 UTC June 6 | 425 cfs |
| East of Ninnekah | 287 | 1,950 cfs at 14:45 UTC June 6 | 1,110 cfs |

East of Ninnekah is missing 04:30 and 04:45 UTC June 6. No data imputed. Peak refers to the largest **available sampled value**, not a continuous or annual peak estimate. The 5h45m separation is a difference in sampled maxima, not an estimate of hydraulic travel time. Both sites share one episode.

For June 6, average the samples only in complete half-open 24-hour windows. At Cement, starts at 00:00, 05:00 and 06:00 UTC give 391.948, 424.812 and 423.333 cfs respectively. At East of Ninnekah, 00:00 UTC is incomplete; starts at 05:00 and 06:00 give 1,105.573 and 1,117.823 cfs. The 05:00 window is closer to the published daily mean at both sites for this date. This compatibility does **not** authenticate the provider's historical aggregation rule, weighting, or day boundary. June 7 windows starting at 05:00 or 06:00 UTC exceed available coverage; they are withheld rather than treated as full-day estimates. Do not join daily rainfall to minutes or validate a field runoff peak without exact rainfall support, provenance and an independently frozen observation window.

`series.txt` stores the sorted numeric projections as space-separated values, with `value*count` denoting repetition. UTC start, 15-minute grid, and explicit missing positions live in `reconcile.py`; the sums and index-weighted sums were calculated separately from the displayed responses before transcription. Rebuild with `python3 -I reconcile.py | cmp summary.json -`. No funding, FY2025 outcomes, rainfall values, or model parameters were accessed by this check.
