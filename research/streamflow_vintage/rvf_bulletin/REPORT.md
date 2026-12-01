# Archived Saint Helena numerical stage: bulletin identity and clock gate

**Feasibility passed for numeric archived stage, not for independently verified decision-time receipt.** Five complete NWS Russian/Napa RVFRN bulletin members in a bounded public archive yield **545 numeric hourly forecast values** for SHEC1 across overlapping forecasts of one previously examined storm. They are forecast values, not observed stages, independently sampled episodes, training examples for funding, or forecasts that were available at the nominal 12:00 UTC cycle.

## Acquire and identify

The [CNRFC product catalogue](https://www.cnrfc.noaa.gov/about/products_summary.php) identifies RNORVFRN as the Russian/Napa deterministic river forecast. Query the [IEM AFOS retrieval service](https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?help=) for only RVFRN from KRSA and February 4 06:00 through February 5 18:00 UTC, 2024, per `iem.url`. The exact downloaded ZIP is preserved. Its five text members self-identify as FGUS56 KRSA/RVFRN. The [IEM archive documentation](https://mesonet.agron.iastate.edu/info/datasets/#afos) describes NOAAPort feed ingestion and archive backfill; the response contains no original message-level receipt logs. The ZIP filesystem timestamps are packaging metadata, not dissemination. A separate probe of the CNRFC directory and two candidate direct filenames was inconclusive (HTTP 403/404 and one timeout). It does not establish provider archive absence. The text is provider-authored but was recovered from IEM.

## Three matching labels, two distinct clocks

| Graphic bucket | Graphical posting label and bulletin SIM/SHEF DC, UTC | Text bulletin display (matches IEM member timestamp) | WMO heading (UTC) | Forecast hours |
|---|---|---|---|---:|
| Feb 4, 12–18 | Feb 4, 16:05 | Feb 4, 16:09 | Feb 4, 16:10 | 116 |
| Feb 4, 18–00 | Feb 4, 21:18 | Feb 4, 21:26 | Feb 4, 21:27 | 111 |
| Not queried in the preceding graphical audit | Feb 5, 03:26 | Feb 5, 03:47 | Feb 5, 03:48 | 105 |
| Not queried in the preceding graphical audit | Feb 5, 10:31 | Feb 5, 10:40 | Feb 5, 10:40 | 98 |
| Feb 5, 12–18 | Feb 5, 17:02 | Feb 5, 17:07 | Feb 5, 17:07 | 115 |

For all three dates and buckets with matching graphics, the [archived graphical posting label](../rvf_clock/REPORT.md) equals the bulletin's internal generation clock; the separate bulletin display clock follows it by 4, 8 and 5 minutes. This establishes exact clock-label correspondence for the same station and provider, not raster/numeric value equivalence or proof that the graphic itself was historically delivered at that minute. For the 16:05 case, the earliest decoded forecast valid hour is 17:00 UTC, 50 minutes after the 16:10 heading. Neither a header label nor the IEM ZIP confirms first receipt. Nothing here authenticates the historical dissemination of a separate deterministic or HEFS CSV.

Only the explicit `.ER SHEC1 ... Z ... DUE/HGIFE/DIH01` blocks are decoded: the [NWS SHEF manual](https://www.weather.gov/media/mdl/SHEF_CodeManual_5July2012.pdf) defines English-unit instantaneous forecast river stage (ft) and hourly spacing for these codes. SIM and embedded DC agree for all five. Header-based issuance timestamps and valid times are stored separately. Values are straight decimal transcription; no forward fills, observations, other sites, values from graphs, or unit conversions are used. The earlier HADS series is stage from the same station lineage, not a second gauge. Datum, approved observed values, correction lineage and actual receipt are not certified here.

## Replay and scope

Two strict runs produced identical bytes, and an independent AWK pass over the original members reproduced all five series lengths. The parser restricts the ZIP membership and checks both pinned SHA-256 inputs before decoding. An initial parser rejected legal terminal slashes and an ambiguous hour/minute parse; explicit rightmost two-minute parsing and optional final delimiters now give verified schedules without modifying the source. Do not use the decoded file for operational forecasting.

```bash
set -o pipefail
sha256sum -c SHA256SUMS
d=$(mktemp -d)
python -I -S extract.py iem.zip ../rvf_clock/receipt.json "$d/values.csv" | cmp - receipt.json
gzip -dc values.csv.gz | cmp - "$d/values.csv"
```

This closes only a bounded numerical acquisition gate. A score on these already examined episodes would be descriptive; no score reported here. Next, lock an independent selection and temporal holdout rule before acquiring a broader gauge-stage cohort, authenticate datum and release/revision metadata, and compare to explicitly eligible observed-stage persistence. No new FEMA labels, participant work, frozen Track A changes or FY2025 access.
