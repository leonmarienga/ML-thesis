# Hurricane Harvey: the event clock is not the report clock

The [NWS Austin/San Antonio Harvey event page](https://www.weather.gov/ewx/wxevent-2017harvey), Preliminary Local Storm Reports, reproduces a summary header dated 28 August 2017 at 18:41 CDT (23:41 UTC). The bounded audit transcribes its first eleven printed reports, retaining row order and duplicates: nine rainfall entries followed by two flash-flood entries. This is a contiguous documentary slice of one summary, not a random sample or an enumeration of the underlying event. The city/coordinate labels identify displayed records, not durable station or road identifiers.

Two repeated display-key groups (Smithville and Cistern) reduce nine rainfall entries to seven distinct display records. The unweighted numeric mean moves from 24.127 to 23.061 inches; neither number represents an areal average because reported accumulation windows and station selection differ. The Fayetteville event line says 06:00 while the note describes accumulation through 07:00; keep the printed event clock for a clock-risk illustration, quarantine the accumulation interval pending the original station record. At 12:00 UTC the two readings of its clock both fall on the admitted side of the event-clock illustration.

| Cutoff UTC | Distinct displayed rows eligible by event time alone | Eligible by the reproduced summary header and event time | Exact receipt verified |
|---|---:|---:|---:|
| Aug 28 12:00 | 8 | 0 | 0 |
| Aug 28 18:00 | 9 | 0 | 0 |
| Aug 29 00:00 | 9 | 9 | 0 |

The event clock describes the stated phenomenon; the header clock describes this particular documentary issue. It does not prove publication or receipt of the exact bytes at a target decision endpoint. Earlier bulletins might contain overlapping rows; none was matched here, so do not infer first availability or say the information was unavailable in every source. The two flash-flood rows are reports of access problems, not independent road-sensor data, duration, vehicle eligibility, transport capacity or clearance. Do not convert non-reported locations to zero.

[NWS product guidance](https://www.weather.gov/bgm/helpLocalStormReports) distinguishes preliminary reports from summaries and describes heterogeneous input sources. [NCEI SRRS](https://www.ncei.noaa.gov/products/weather-climate-models/service-records-retention) is a candidate original bulletin archive, but the exact gateway bulletin, correction identifier and historical endpoint receipt were not retrieved. The [NCEI Storm Events user guide](https://www.ncei.noaa.gov/access/storm-events-database/assets/pdf/Storm_Events_Database_User_Guide.pdf) describes a later publication workflow; an event begin time from that curated product does not supply an operational receipt. Use a separately verified historical arrival log or a preregistered issue-only sensitivity, not the latest record, for any subsequent time-based forecast study.

Run `python audit.py` against the archived typed CSV; local time conversion uses America/Chicago. No independent forecast or funding validation, FY2025 outcome access, changes to frozen Track A or edits to the sealed review package.
