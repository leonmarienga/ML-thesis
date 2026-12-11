# Tornado warning lead time depends on the clock and location

**Status: authentic documentary reconstruction, two historical cases.** This checks issuance and retrospective hazard reference times, not household receipt, protective action, forecasting accuracy, losses or FEMA obligations. The two high-impact events were chosen as illustrative case studies; no population estimate or comparative office performance is inferred.

| First matched warning | Retrospective touchdown reference | City reference as described by NWS |
|---|---:|---:|
| Moore 2013, warning 0024 | 16 minutes of issue lead | 36 minutes to reported city impact |
| Joplin 2011, warning 0031 | 17 minutes of issue lead | about 19 minutes to western suburbs |

The two definitions reverse the order of the reported lead times, although the one-minute touchdown difference is not meaningful at this precision. More importantly, the city endpoints are not harmonized: the Moore summary describes when the tornado struck the city; the Joplin assessment estimates arrival in western suburbs. Neither is a matched point-exposure clock for the whole city.

**Moore.** The initial [NWS warning 0024](https://mesonet.agron.iastate.edu/wx/afos/p.php?e=201305201940&pil=TOROUN) names Moore and Newcastle. Its 19:40 UTC issue and 20:15 UTC nominal expiration are explicit. The [NWS impact summary](https://www.weather.gov/news/130528-potus) gives 36 minutes, implying 20:16 UTC for its city reference, not a separately timed observation. The [event survey](https://www.weather.gov/oun/events-20130520) gives 13:56 CST, equal to 14:56 CDT and 19:56 UTC; reading the survey field as daylight time would introduce an hour error. The [19:56 UTC update](https://mesonet.agron.iastate.edu/wx/afos/p.php?e=201305201956&pil=SVSOUN) refers to a 19:55 UTC confirmed tracking report, not a new earlier publication or a correction of the survey’s touchdown reference. A [separate warning 0026](https://mesonet.agron.iastate.edu/wx/afos/p.php?e=201305202001&pil=TOROUN) issues the Moore/South Oklahoma City emergency message at 20:01 UTC, with nominal validity to 20:45 UTC. That is 15 minutes to the city reference. Original nominal windows overlap by 14 minutes; only the second original window spans that report-derived impact time. This does not establish continuous polygon coverage at any point: later amendments, actual path intersection and recipient receipt were not reconstructed.

**Joplin.** The [NWS service assessment](https://www.weather.gov/media/publications/assessments/Joplin_tornado.pdf#page=23) matches the event to [warning 0031](https://mesonet.agron.iastate.edu/wx/afos/p.php?e=201105222217&pil=TORSGF). [Warning 0030](https://mesonet.agron.iastate.edu/wx/afos/p.php?e=201105222209&pil=TORSGF) references northeastern Joplin, but the [assessment identifies a different storm cell](https://www.weather.gov/media/publications/assessments/Joplin_tornado.pdf#page=19). A city-name/earliest-product shortcut would inflate the reported suburbs lead from 19 to 27 minutes. The local siren activation precedes that reference by 25 minutes, a different communication clock, not a recipient receipt. The assessment reports an official confirmation statement five minutes after estimated touchdown; early warning and subsequent confirmation are different features.

## Admission rule for the thesis prototype

A ledger should bind a message to its hazard episode, product identity, spatial support and edition. Retain forecast issue, first verified recipient access where available, motion/observation reference and validity separately. Define the target as a dated point or fixed spatial support before calculating lead. Do not convert a product’s issue time into a known receipt, substitute a later retrospective survey into predictors, or treat a name match as spatial or event verification. These two 2011/2013 episodes add a documented counterexample, not an admissible funding or operational effectiveness result. No model was fitted and no embargoed data were read.

[Clock ledger](CLOCKS.csv) is a narrow transcription of public products and assessments. The replay converts each stated offset; an independent local-clock calculation checks the four contrasts and validity diagnostics. No original alert delivery log or complete warning edition series was obtained.

```sh
sha256sum -c SHA256SUMS
python -I replay.py | cmp RESULTS.json -
python -I verify.py | cmp VERIFICATION.txt -
```
