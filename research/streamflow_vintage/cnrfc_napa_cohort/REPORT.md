# Napa three-event archive availability result

All six exact archives in the [precommitted protocol](PROTOCOL.md) were retrieved as dated ZIPs, with no nearby substitutions. Both products contained the two scheduled UTC valid timestamps and the documented Saint Helena code SHEC1, with QINE only for that point. The archive can support a later, small matched discharge diagnostic if quantity, observation and timing gates pass. No forecast or observation value was evaluated, and no performance, independence from calibration, or operational accuracy is claimed.

| Fixed nominal 12 UTC cycle | Ensemble SHEC1 QINE columns | Deterministic columns | Ensemble / deterministic reported modification UTC | Clock consequence |
| --- | ---: | ---: | --- | --- |
| 2019-02-26 | 59 | 1 | Both 2019-02-28 22:41:03 | Object modification after **both** verification times |
| 2023-01-09 | 42 | 1 | 2023-01-09 17:16:12 / 16:43:13 | Both same day before +24h; first release not established |
| 2024-02-04 | 43 | 1 | 2024-02-04 16:38:40 / 16:05:33 | Both same day before +24h; first release not established |

Archive ensemble count changes by vintage; don't reshape older files using today's count. The control site is selected by the [CNRFC station crosswalk](https://www.cnrfc.noaa.gov/obsRiver.php?id=SHEC1) and [USGS observation catalog](https://waterdata.usgs.gov/ca/nwis/uv/?site_no=11456000), not by similar names. The provider's [flow-code definitions](https://www.cnrfc.noaa.gov/deterministicHourlyProductCSV.php) support a discharge comparison but cannot establish actual release for any of these files. The 2019 last-modified value is 58 h 41 min 3 s after the cycle; it is also after both intended targets. Present object timestamps do not say whether an earlier copy existed. Exclude that pair from any timing-qualified analysis unless independent earlier publication evidence is located. For 2023/24 do not turn these values into receipt or actual lead times. Neither the 2019 case nor the others are unexamined confirmatory results.

[Receipt](receipt.json) records exact URLs, digest, member names, response status, parameter counts and validity timestamps. [HTTP fields](retained-http.json) and [second integrity check](verify.json) corroborate recorded hash and ZIP CRC checks. Two standard-library reads produced byte-identical JSON. Use a fresh destination to reproduce the six predefined requests:

```bash
python -I -S inspect_cycles.py local-napa-archives --acquire > replay.json
python -I -S inspect_cycles.py local-napa-archives > repeated.json
cmp replay.json repeated.json
```

Fresh transfers may have new response metadata or changed source bytes; consult the original hashes before assigning the same identity. The raw authoritative ZIPs remain at the six URL paths in the receipt. The prior October Feather/Yuba example remains a different schema-only case. Frozen Track A and all FY2025 outcomes remain untouched.

**Next:** For an archive-only descriptive comparison, preregister the matched deterministic vs ensemble-median discharge measures, acquire only pinned USGS 11456000 parameter 00060 outcome windows, and block uncertain quantity/cycle or sparse observation rows. No persistence benchmark without knowing what observations were available at the forecast origin. An operational conclusion would require independently time-stamped posted versions and new episodes.
