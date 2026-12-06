# Nashville March 2021: paired warning and sampled stage timing

**Authentic, outcome-selected positive technical control.** This tests whether the pipeline can separate real warning editions, issue clocks and measured stage crossings in a positive case. It does not estimate warning sensitivity, skill or operational user lead time. The unit is one event, not two independent warnings. This episode differs from the cited Napa pilots; a February 2019 Guerneville candidate was set aside as the same storm as the February 2019 Napa vintage. Neither claim indicates a comprehensive overlap audit against all possible training sources.

The [USGS site](https://waterdata.usgs.gov/monitoring-location/USGS-03431500/) and [USGS–NWS crosswalk](https://apps.usgs.gov/rtfi-map/gage/03431500/) identify Cumberland River at Nashville, USGS 03431500 / NWS NAST1. The [NWS event report](https://www.weather.gov/ohx/20210327) identifies the episode. The retained USGS response is one approved, unqualified, local stage series (00065, feet), not NAVD88 elevation or discharge. All 241 expected 30-minute samples are present from March 27 at 00:00 through April 1 at 00:00 UTC. The warning itself states the historical 40.0-foot threshold, so no modern threshold conversion is assumed.

## What the two pre-crossing editions said

The start transition was bracketed at **March 29 00:00–00:30 UTC** (39.99→40.03 ft). The end transition was bracketed at **March 30 14:30–15:00 UTC** (40.10→39.93 ft); 77 consecutive samples were at or above the threshold. The unique sampled peak was **40.55 ft at March 30 01:00 UTC**, corroborated in the [USACE retrospective account](https://www.dvidshub.net/news/398985/nashville-district-dams-saved-18-billion-march-flooding). Samples do not reveal exact sub-cadence transitions or any brief excursions between readings.

| NWS authored edition (UTC) | Authored before sampled onset bracket | Forecast onset vs. sampled bracket | Forecast crest vs. sampled peak | Forecast end vs. sampled bracket |
|---|---:|---:|---:|---:|
| Mar 28 08:25, initial warning | 15 h 35–16 h 05 | 8 h 19–8 h 49 early | 13 h early, +1.35 ft | 6 h 51–7 h 21 late |
| Mar 28 15:40, continuation | 8 h 20–8 h 50 | 5 h 12–5 h 42 early | 19 h early, +1.35 ft | 6 h 51–7 h 21 late |

The continuation narrowed the onset discrepancy while moving the predicted crest six hours earlier, worsening its discrepancy. Peak heights are explicit bulletin prose; dates are the gauge-specific begin/crest/end fields, decoded using [NWS H-VTEC guidance](https://www.weather.gov/bmx/vtec). These are archived WFO warning summaries, not the original complete numeric RFC hydrograph. The authored times align header and archive naming, but public dissemination and actual receiver availability are unverified. Do not equate the authored lead with actionable warning time.

The [Mar 28](https://www.tn.gov/tema/news/2021/3/28/flash-report--1---severe-weather.html) and [Mar 29](https://www.tn.gov/tema/news/2021/3/29/flash-report--2---severe-weather.html) state reports relay 41.9 and 40.7 ft projections, respectively. They are contextual, not gauge observations; the analyses do not splice those reports into the NWS version chain.

## Archive and replay limits

A single five-day FLS request hit the 100-return cap and missed the March 28 continuation. Ten daily uncapped-within-limit partitions (1–64 members each) yielded 259 file entries, 244 distinct filenames and 12 matching member identities. This is query coverage, not a certification that every originally disseminated product survived. We scanned the member bodies rather than looking up repeated filenames; two distinct March 30 21:17 texts share the same archive filename but record a cancellation and a separate advisory. The same-minute March 28 initial warning and cancellation of its preceding advisory also stay separate. Later warning texts carry retrospective or updated timing, not independent pre-crossing forecasts. No scores for them or for gauge/model skill were generated.

[Exact matched member bytes](NAST1-members.zip) and the [compressed USGS receipt](USGS.json.gz) are preserved. [Archive queries and raw hashes](ARCHIVE.csv), [version ledger](versions.csv) and [numeric result](RESULTS.json) describe the observed extraction. The query ZIPs may change container metadata when recreated; hashes describe retrieved objects. If those original ZIPs are available under their local partition names, use `collect.py EXTRACTION.zip` and compare the ledger and matched member hashes. The smaller exact staged bundle is sufficient for the following clean evaluation:

```sh
sha256sum -c SHA256SUMS
python -B -I -S audit.py reconstructed.csv | cmp - RESULTS.json
cmp reconstructed.csv versions.csv
node verify.cjs | cmp - CHECK.txt
```

No funding outcomes, Track A modifications, real-time warning delivery or field-effectiveness claims. A prospective next study needs an independently defined event roster including non-crossings, authenticated dissemination or receipt where relevant, and matched uncertain forecast and observational timestamps.
