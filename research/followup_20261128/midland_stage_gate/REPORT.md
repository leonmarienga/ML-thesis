# MIDM4: same site label and minute, conflicting published peak values

The [locked comparison](PROTOCOL.md) fixed the issue, target site, event window and no-score criterion before reading the outcomes. The [archived May 19 statement](../midland_forecast_intake/REPORT.md) forecasts an approximate stage crest and supplies an encoded crest time. This check asks whether its physical verification target can be unambiguously identified, not whether the warning or model worked.

The [NOAA gauge API](https://api.water.noaa.gov/nwps/v1/gauges/MIDM4) explicitly links MIDM4 at Midland to USGS 04156000. The [USGS Peaks query for that site and water year 2020](https://api.waterdata.usgs.gov/ogcapi/v1/collections/peaks/items?f=json&monitoring_location_id=USGS-04156000&water_year=2020&limit=10&skipGeometry=true) returns one gage-height row and one discharge row. Both encode May 20, 16:30 UTC, the same listed minute as the NOAA historic crest.

| Archive representation | Gage height (ft) | Discharge (ft³/s) | Native status |
| --- | ---: | ---: | --- |
| NOAA NWPS historical crest | 35.05 | 42,255 | preliminary field literal R; olddatum false |
| USGS Peaks, water year 2020 | 35.14 | 51,800 | qualifiers null; separate stage and discharge rows |

The cross-catalog differences are 0.09 ft and 9,545 ft³/s. The agreeing clock does not make the values equivalent, confirm accuracy, or establish an independently observed quantity. We neither choose a preferred value nor attribute the disagreement to a revision or physical cause. The USGS rows have their own recent modification timestamps; NOAA's crest flag has no independent release or datum implication in this check.

The NOAA response has no vertical datum entry. The [current USGS station page](https://waterdata.usgs.gov/monitoring-location/USGS-04156000/) gives gage/land altitude 579.47 ft NAVD88, but its separate continuous NAVD88 elevation series begins in October 2020. The [Fall 2020 NWS newsletter's indexed graphic](https://www.weather.gov/media/dtx/spotter/Spotter.pdf#page=3) labels the Midland hydrograph with a 580.28 ft gauge-zero and shows 35.05 ft. The PDF download timed out; the index view is secondary corroboration of publication and a datum lead, not an authenticated basis for converting the May 19 forecast or equating the two heights. None of the available evidence fixes the common historical reference or reconstructs a rating curve.

The [NWS event narrative](https://www.weather.gov/dtx/HistoricFlooding-May-17-20-2020) reports upstream dam failures later in the event. Any forecast comparison would also need to distinguish the May 19 information set from a post-issue regime change. **No paired stage or timing score was computed.** The two 2020 catalog readings are descriptive references only, not independent validation, public receipt, infrastructure effects, or funding targets.

Both APIs returned HTTP 200 on December 3 at 02:09 UTC. The exact USGS JSON is saved; the NOAA record was extracted only for May 2020 and carries the digest of the complete 27,806-byte response. The full NOAA listing is not bundled. `python -I verify.py | cmp CHECK.txt` verifies catalog identities, the listed minute, typed quantities and source disagreement. No FY2025 FEMA outcome or frozen Track A data was accessed or modified.
