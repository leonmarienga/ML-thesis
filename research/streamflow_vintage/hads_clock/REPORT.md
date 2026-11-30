# Saint Helena: observing a bulletin clock without assuming receipt

**Feasibility outcome.** The NOAA hydrometeorological archive retains station observations inside clock-bearing NWS messages. Across two bounded daily files we found 192 exact quarter-hour SHEC1 river-stage records. Their message heading times are 2–4 minutes after the observation times. This establishes a separate archived heading time, not a measurement of feed or end-user latency. The same files contain **no SHEC1 discharge**. The archive cannot supply a like-for-like decision-time persistence baseline for the prior discharge comparison on this evidence.

## Bounded source probe

This is a provenance audit on the already examined February 2024 episode, not a new held-out evaluation. Downloaded the four NOAA/NCEI DSI 6328 objects for file suffixes 035 and 036 in the [2024 raw archive index](https://www.ncei.noaa.gov/data/nws-hydrometeorological-automated-data-system/archive/2024/). The provider describes [HADS upstream acquisition and translation](https://hads.ncep.noaa.gov/WhatIsHADS.shtml) and [the archive's scope](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01673). The metadata at both suffixes identifies SHEC1 as a Napa River gauge near Saint Helena, operator feed label USGS01 and DCP address DDEC363C. It lists HG and VB; the data agree. QINE is a separate forecast streamflow convention, not the quantity reported by these HADS lines.

| Daily data suffix | SHEC1 observation day | HGIRG stage slots | VBIRG non-discharge slots | Difference between heading and observation |
| --- | --- | ---: | ---: | ---: |
| 035 | February 3, 2024 UTC | 96 | 96 | 2–4 minutes, stage |
| 036 | February 4, 2024 UTC | 96 | 96 | 2–4 minutes, stage |

Do not infer the observation day from the suffix. The parser takes the unambiguous date and time from the SHEF row. By the [SHEF manual](https://www.weather.gov/media/mdl/SHEF_CodeManual_5July2012.pdf), type HG is river stage and the absent time zone defaults to Zulu. The NWS [WMO heading guide](https://www.weather.gov/tg/headef) describes the heading's day/hour/minute as preparation or reporting time, according to product; the [heading definition](https://www.weather.gov/tg/head) distinguishes this from other time conventions. Here **the heading is not an independently authenticated timestamp of actual dissemination or receipt**. No interpretation is assigned to the undocumented numeric archive markers, and the outer HTTP object modification is not a bulletin clock.

At the fixed February 4, 12:00 UTC nominal cutoff, the latest stage observation whose **heading** passes the cutoff was observed at 11:45 and embedded under header `SRUS90 KWOH 041148` (11:48 UTC). Do not treat this as proof it was available to the user at 12:00. The HTTP copies were modified later than these individual observations; none supplies historical per-subscriber receipts. These records also come from a USGS feed, so they are a different message lineage, not an independent physical gauge. No stage-to-flow transformation or forecast scoring was attempted; a rating curve would need its own validated vintage and reference datum.

The IEM [parsed HADS bulk schema](https://mesonet.agron.iastate.edu/pickup/hads/) advertises observation-valid time and qualifiers but not raw heading or receipt. Its [text archive documentation](https://www.mesonet.agron.iastate.edu/info/datasets/afos.html) cautions that many SHEF messages were intentionally culled. Do not fill a raw NOAA gap by silently treating the parsed observation time as receipt. A future stage-only prospective study needs a stage forecast with matching gauge and datum, independently selected episodes, and bounded actual feed-receipt evidence. This is not evidence about FEMA obligations.

## Reproduce

Recover exactly the four objects by their names in [upstream-SHA256SUMS](upstream-SHA256SUMS) from the 2024 index. Files are not duplicated in GitHub; the complete station subset, object identity and clock fields are in `receipt.json.gz`. Object headers were recorded separately for four HTTP 200 responses. The parser produced byte-identical receipts twice. An independent streaming shell check found the same 96 HGIRG and 96 VBIRG rows per data object.

```bash
python -I -S extract.py /path/to/four/pinned/objects > /tmp/hads-shec1.json
gzip -dc receipt.json.gz | cmp - /tmp/hads-shec1.json
sha256sum -c SHA256SUMS
```

Frozen Track A and the FY2025 outcome reservation were untouched.
