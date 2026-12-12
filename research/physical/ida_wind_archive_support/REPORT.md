# Hurricane Ida RQ2: one coastal wind peak can have very different archive support

**Finding.** At Pilot's Station East (PSTL1 / 8760922), two official NOAA archives reproduce the same observed wind maximum in the selected window: 47.2 m/s sustained and 57.1 m/s gust at 12:48 UTC on August 29, 2021. But the wind record in NOAA CO-OPS ends at **15:42 UTC**, 73 minutes before the reported Louisiana landfall reference of 16:55 UTC, and the NDBC standard-meteorological archive has no usable station winds after **13:36 UTC** in the window. The peak is a measure of the recorded samples, not the site's complete storm peak. Later pressure readings at the same station rule out inferring that all station streams are absent: in the same window 71 pressure values with all-zero flags survive, including 23:54. This does not establish the cause of the wind gap.

## Bounded retrospective comparison

Use August 29 12:00–24:00 UTC and 120 six-minute slots for the three [CO-OPS wind](https://api.tidesandcurrents.noaa.gov/api/prod/) series. Count paired nonblank speed and gust with flags 0,0 under the [API field definitions](https://api.tidesandcurrents.noaa.gov/api/prod/responseHelp.html#wind). NDBC counts refer to standard-met wind fields rather than every timestamp with any variable. Do not align all records to an hourly average or fill unavailable values with zero.

| Site / product | Usable wind times | Speed maximum, m/s and UTC | Gust maximum, m/s and UTC |
|---|---:|---|---|
| Pilottown CO-OPS 8760721 | 120/120 | 28.4 at 16:24 | 38.2 at 16:06 |
| Pilot's Station East CO-OPS 8760922 | 38/120 | 47.2 at 12:48 | 57.1 at 12:48 |
| Pilot's Station East NDBC PSTL1 | 13 (67 file rows) | 47.2 at 12:48 | 57.1 at 12:48 |
| Grand Isle CO-OPS 8761724 | 105/120 | 32.4 at 17:30 | 43.9 at 16:00 |
| Grand Isle NDBC GISL1 | 94 (95 file rows) | 32.4 at 17:30 | 43.9 at 16:00 |
| Southwest Pass NDBC BURL1 | 12 hourly values | 46.6 at 12:00 | 54.0 at 12:00 |

- Pilot's Station East has 82 absent CO-OPS wind timestamps and no wind data returned for August 30–31. The two archives agree at all 13 common wind times, with 25 additional usable CO-OPS times and no NDBC-only times. At Grand Isle all 94 usable NDBC wind times join to CO-OPS, but only 81 match exactly per field at the supplied precision. The maximum differences are 0.7 m/s for speed and 1.6 m/s for gust; the cause of the same-time differences is not established. Fifteen Grand Isle CO-OPS timestamps are present with blank wind values and flags 1,1; do not interpret those flags as quantitative exceedance observations.
- The [NHC tropical cyclone report, Table 3 p. 27](https://www.nhc.noaa.gov/data/tcr/AL092021_Ida.pdf#page=27) lists PSTL1 at 20 m with 92/111 kt and incomplete-record markers ([Table 3 footnotes p. 101](https://www.nhc.noaa.gov/data/tcr/AL092021_Ida.pdf#page=101)); 47.2/57.1 m/s round to those values. CO-OPS and NDBC can contain the same station measurements, not independent replicates. BURL1's report entry is 90 kt at 12:50 UTC for a 10-minute mean, with a 114 kt gust and 38 m sensor height. The retrieved standard-met hourly rows do not resolve that reported 12:50 value or its sampling support. Do not conflate site height, averaging period, or gust time with the named storm's center intensity. For Pilottown, the Table 3 printed longitude 89.56 W differs from CO-OPS 89.2588 W; withhold a spatial join until the historical station position is reconciled. No proximity-based substitution of the two Southwest Pass sites.

## Documentary availability

In [the 14:00 UTC tropical cyclone update](https://www.nhc.noaa.gov/archive/2021/al09/al092021.update.08291354.shtml) NHC reports recent PSTL1 97/121 mph and Southwest Pass 102/116 mph. It does not give the measurement time for those pairs. These are not necessarily the maxima from later archives. The IEM preserved messages with nominal keys 14:00, 16:00 and 16:55 contain WMO clocks 13:55, 15:57 and 16:53. The [16:55 update](https://www.nhc.noaa.gov/archive/2021/al09/al092021.update.08291653.shtml) uses about 16:55 as the landfall reference; neither message clock proves real-time observation arrival or public/recipient receipt. Do not use any later-corrected archive as a decision-time feature. At most, this supports a retrospective station-specific coverage audit; multiple products and stations remain one episode. No evidence on damage, aid, funding or model improvement is established.

## Reproduction

Download the inputs to a fresh directory using the URLs and filenames in the [source list](SOURCES.tsv), then match the exact [input hashes](SOURCE_SHA256SUMS). The standard-meteorological compressed-text server returned 403 in this environment; the official NDBC THREDDS NetCDF copies succeeded. The three NHC operational texts are pinned public IEM retranscriptions; no bulletin recipient records were used. Run `python -I -B replay.py /path/to/inputs | cmp RESULTS.json -` with SciPy, and `node verify.mjs /path/to/inputs-and-results` with Node 22 or later. The JS independently checked six CO-OPS wind maxima, pressure support and bulletin timestamps; Python also compares NetCDF and JSON point by point. No funding outcomes or embargoed files were used.
