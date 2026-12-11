# Ellicott City: a rain gauge and a mainstem crest do not describe every tributary

A matched documentary contrast of the 30 July 2016 and 27 May 2018 floods rejects a simple scalar exposure shortcut for these two cases. Three-hour rainfall totals at the same Ellicott City point gauge (ELYM2) were 6.60 and 6.56 inches, a decrease of 0.61%. The Patapsco River stage peak was more than 3 ft lower in 2018, yet the estimated peak discharge increased at every sampled tributary. These quantities have different measurement supports and are not interchangeable.

| USGS indirect-measurement reach | 2016 peak (ft³/s) | 2018 peak (ft³/s) | Change |
| --- | ---: | ---: | ---: |
| 01589017 Hudson Branch | 2,750 | 3,000 | +9.09% |
| 01589019 Tiber Branch | 2,100 | 2,700 | +28.57% |
| 01589021 New Cut Branch | 3,320 | 6,160 | +85.54% |

Sources: [USGS fact sheet, storm descriptions and Table 2](https://pubs.usgs.gov/fs/2021/3025/fs20213025.pdf#page=4); the [alternate USGS edition](https://pubs.usgs.gov/fs/2021/3025/fs20213025_old.pdf#page=4) agrees on all six discharges and the stated methods. Agreement across editions is a transcription check, not independent ground truth. The [NOAA MRMS event analysis](https://inside.nssl.noaa.gov/mrms/2018/05/the-ellicott-city-md-flash-flood-event/) is contextual rainfall evidence, not a gauge-to-basin conversion.

Scaling each 2016 reach peak by the common point-rainfall ratio 6.56/6.60 gives a mean absolute error of 1,246.505 ft³/s against the three 2018 estimates, versus 1,230 ft³/s for using the unscaled reach peaks. The scaling worsens the comparison at all three reaches. This is a retrospective falsification example, not a predictive experiment or an optimal downscaling model. The three errors describe one 2018 episode, not three independent tests. The near equality of two storm totals says nothing about equality of rainfall intensity, centroid, or basin-average totals.

## Admission boundaries

- Hudson's peak was estimated using a culvert-and-road-overflow computation; the other two peaks used slope-area reconstruction. The two slope-area peak times are unknown; the county's approximate Hudson times refer to **stage** at the site. Neither averaging reach errors nor observing increases permits adding the three peaks as a measured outlet peak. Keep individual hydrographs and routing separate.
- USGS attributes upper Main Street flooding to tributary overflow and notes that the lower street can be affected by branches or the Patapsco. The report suggests possible 2018 backwater, without establishing the timing or a causal fraction. This is not evidence of an independently measured pluvial label at a fixed point and does not validate the fictional [gate-and-ponding test](../../synthetic/flood_connectivity_ponding/REPORT.md).
- The [USGS post-2018 surface model](https://data.usgs.gov/datacatalog/data/USGS%3A5ff5ef60d34ea5387df034a2) is a survey lead, not confirmed pre-storm bare-earth, culvert geometry, or a decision-time input. The [published WRF-Hydro study](https://repository.library.noaa.gov/view/noaa/73719) uses these two events in its study design; neither event should be counted as an untouched test of that published work.
- A proper next comparison needs upstream spatial rainfall matched to a consistent support and event-era structures, timestamped reach observations and independently selected episodes before evaluating a timed warning policy. Keep all sites from each storm together. The audits furnish no new funding labels, geographic need estimate or road access/time-series claims.

Reproduce with `python -I -B verify.py`; the output must match [the retained transcript](REPLAY.txt). Paired percentages and per-reach arithmetic were recomputed with exact fractions, then checked against an algebraic aggregate equality. No FY2025 outcomes or frozen Track A changes.
