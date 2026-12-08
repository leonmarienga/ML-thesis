# Montpelier crosswalk: two chart issues matched to source guidance, not receipt

**Complete bounded retrieval and independent replay.** The [locked design](PROTOCOL.md) retrieved all 12 specified day/product partitions from the [IEM AFOS archive](https://mesonet.agron.iastate.edu/wx/afos/list.phtml). The returns contained 121 distinct text products, ten RVFBTV station guidance records for MONV1 and six local warning/update segments belonging to one KBTV river flood warning (FL.W.0007; one NEW, four EXT, one CAN). No capped result or out-of-window member appeared. Archive completeness outside these requests is not established.

| Archived KTAR guidance | Local SHEF creation / body label, converted to UTC | WMO header | Numeric anchor and observed context |
| --- | --- | --- | --- |
| RVFBTV_202307101508 | July 10 15:08 | July 10 15:16 | 19.80 ft forecast crest; 12.13 ft observed at 14:45 UTC |
| RVFBTV_202307110755 | July 11 07:55 | July 11 07:59 | 20.32 ft forecast crest (20.3 on graph/table); 20.33 ft observed at 07:45 UTC |

Both issue keys and numeric anchors align with the chart editions in the [NWS after-action report](../montpelier_202307_aar/REPORT.md) and [FEMA redisplay](../montpelier_fema_briefing/REPORT.md) respectively. The first chart also matches the guidance's latest observation. The second chart instead contains a **20.58-ft sample at 09:45 UTC**, two hours after the bulletin's 20.33-ft sample. Thus a retained graphic combines the same older forecast edition and a newer observation overlay. The newer overlay must not enter an as-of-issue predictor or be called the forecast's input. The WMO clock also does not equal creation: it is 8 and 4 minutes later, respectively, in these two cases.

The first local warning has a 15:26 UTC WMO heading, ten minutes after the first KTAR WMO header, and twenty minutes before the plotted graph-creation label. Its text cites a 12.1-ft sample at the same 10:45 EDT and forecasts 19.8 ft around the overnight period. The local warning is a different product; its narrative timing and event validity are not exact substitutes for the RFC guidance schedule. The warning's 19:32 UTC initial validity/onset field, 15:26 header and receipt time are distinct. The initial warning, follow-up editions, one federal deck and two AAR editions are not independent hazard events.

## Replay

The [SHEF manual §4.4.2](https://www.weather.gov/media/mdl/SHEF_CodeManual_5July2012.pdf#page=21) defines DC as the creation date. Here each matched station uses an Eastern local time code and an explicit EDT body date, permitting an unambiguous July offset. The [capture index](INDEX.json) lists exact URLs, response hashes and outcomes; the [input archive](ARCHIVE_INPUTS.zip) contains all 24 exact headers and bodies. Restore into an empty copy of this evidence directory.

```sh
sha256sum -c SHA256SUMS
unzip -q ARCHIVE_INPUTS.zip
python -B -I -S replay.py | cmp RESULT.json
python -B -I -S replay.py --excerpts | cmp MONV1_EXCERPTS.txt
python -B -I -S independent.py | cmp INDEPENDENT.json
```

The independent check reads all original ZIP members through a separate reader and verifies the clock/anchor matches and first warning from source text. The excerpts are scope-limited views, not new products. None of the archived labels authenticates original transmission acceptance, public release, recipient receipt, warning lead time or operational skill. No gauge time series, funding, FY2025 outcomes or revised score. The review package is unchanged.
