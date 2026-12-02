# Hudson Branch: two reported stage crests and a timing discrepancy

The [NOAA ECHM2 gauge response](https://api.water.noaa.gov/nwps/v1/gauges/ECHM2) identifies Hudson Branch near Rogers Avenue at Ellicott City, Howard County, Maryland. Its USGS ID field is blank; this check does not substitute the nearby indirect-computation site or the ELYM2 rainfall gauge. The [NWS regional table](https://www.weather.gov/lwx/springfloods2018) lists two Hudson Branch waves in Ellicott City. Both match the current NOAA gauge catalog exactly on listed stage and minute after converting May local daylight time to UTC.

| 27 May 2018 wave | NWS local table | ECHM2 UTC | Listed stage (ft) |
| --- | --- | --- | ---: |
| First | 16:30 EDT | 20:30 | 258.98 |
| Second | 17:55 EDT | 21:55 | 261.06 |

The [NWS event narrative](https://www.weather.gov/lwx/EllicottCityFlood2018) gives 17:53 local for the Hudson Branch peak, as does the [USGS fact sheet](https://pubs.usgs.gov/fs/2021/3025/fs20213025.pdf#page=4) citing NOAA. That is **two minutes earlier** than NWS's table and the gauge catalog. These sources may share the same gauge observations. No sample history, cadence, rounding convention or revision record was found here to explain the difference. Preserve both times. The prior [field peak study](../ellicott_peaks/REPORT.md) correctly referred to the USGS narrative and did not establish a timestamp for the discharge estimate.

The two stages are **not depths or discharge**. The response has an empty vertical datum array and null inundation zero datum. Its two historic crest rows duplicate the two recent entries, and carry literal flow 0, status O and olddatum false; no inference that physical flow was zero, that these flags establish a usable datum, or that these are four crests. Current API retrieval does not establish what was published or received in 2018. [NOAA's service description](https://water.noaa.gov/about/api) also distinguishes historical crest coverage from historical time-series coverage. No historical telemetry, forecast score, building claim, route state, monetary observation, Track A change or FY2025 access.

The [pre-intake scope](PROTOCOL.md) was recorded 2026-12-02 21:13:30 UTC. The regional page and gauge response both returned HTTP 200 at 21:13:41/42 UTC. The exact 4,284-byte JSON is retained; its SHA-256 is verified by the replay. The 100,073-byte regional HTML SHA-256 is `3c364afc5d3017095d2468d72f2b8f02313e20076713b9149a017df6a9555af1`; only the two original matching rows are retained. Run `python -I verify.py | cmp CHECK.txt`. It verifies site identity, metadata, both table crosswalks and the narrative offset separately.
