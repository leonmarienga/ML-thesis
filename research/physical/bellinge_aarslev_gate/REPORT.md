# Bellinge: a trailing rainfall alternative with substantial archived support

**RQ2 evidence gate, 2026-12-12.** The outside-catchment DMI station at Årslev (06126) supplies measured prior-ten-minute totals. It avoids using the local KM2 series' retrospectively spread tip intensity as a past-only feature. It does **not** establish decision-time availability or how well a station about 10 km east represents local storms. No model or new flood label was produced.

## Source, clock, and identity

- The [DTU release v2](https://doi.org/10.11583/DTU.12513236.v2), its rainfall metadata, and the [data paper](https://doi.org/10.5194/essd-13-4779-2021) identify the weather station, approximate offset, and trailing accumulation in mm. [DMI's observation definitions](https://www.dmi.dk/friedata/dokumentation/meteorological-observations-data) independently define the parameter as an accumulation over the latest ten minutes.
- The 23,512,827-byte station-only ZIP matched Figshare's MD5. A partial initial transfer was completed using two exact HTTP 206 ranges, starting at byte 15,253,504 and byte 19,500,001, with length, Content-Range and full provider checksum checked. No radar archive was acquired. The selected 7,548,443-byte member passed ZIP CRC and SHA-256. Static opcode inspection and fixed-endian array decoding recovered 260,214 unique time keys; no pickle was executed. The compressed archive and raw values are not redistributed here.
- The archive time index carries no explicit time zone. On July 1 in each locked year, the official [DMI observations API](https://www.dmi.dk/friedata/dokumentation/meteorological-observation-api) returned 144 observed UTC keys; 144/144 values matched at the same clock time in each year, versus 114–140/144 under either two-hour shift. This supports unshifted retrospective alignment for these summer windows. It is only a small comparison with another encoding of the same source, not independent measurements. The API's `created` timestamps were all in 2025 for these probes, and cannot authenticate original delivery in 2016, 2017 or 2019.
- The station endpoint reports identical coordinates (10.4398 E, 55.3088 N) in three metadata versions, with boundaries 2019-01-15 and 2019-02-01. The listed changes are barometer and anemometer heights; the records do not establish precipitation instrument continuity. No spatial interpolation from Årslev to the inlet is assumed.

## Matched archive support

May–August UTC in each year. Ten-minute anchors require raw G71F05R inlet levels at both *t* and *t+10*, using the [parent verified minute mask](https://github.com/leonmarienga/ML-thesis/blob/828d9765552c11a634da4722076919374c62d40e/research/physical/bellinge_raw_overlap/REPORT.md). Common eligibility excludes the first 50 minutes and final anchor so all three rainfall windows fit. Each window uses three consecutive 10-minute totals, with assumed delays 0/10/20 minutes. A wet window has at least one strictly positive recorded total. Missing rows, including 177/50/14 station grid keys, remain missing and are not treated as zero.

| Year | Rain zeros / positives (17,712 slots) | Level anchors | Complete at 0 / 10 / 20 min | Wet complete at 0 / 10 / 20 min | Complete under all three |
|---|---:|---:|---:|---:|---:|
| 2016 | 17,051 / 484 | 17,423 | 17,176 / 17,176 / 17,176 | 802 / 802 / 803 | 17,108 |
| 2017 | 17,027 / 635 | 17,630 | 17,578 / 17,578 / 17,578 | 1,052 / 1,051 / 1,050 | 17,576 |
| 2019 | 17,079 / 619 | 16,515 | 16,493 / 16,493 / 16,493 | 935 / 935 / 935 | 16,485 |

There were no off-grid, duplicate, nonfinite, or negative station labels in these seasons. Equal complete-window counts across delays do not mean equal memberships: 51,247 anchors qualify at each delay separately, but only 51,169 qualify in all three. Use that intersection if a later delay sensitivity requires matching the exact population. Ten-minute completeness is not an event count; adjacent windows overlap and dry windows dominate. The delay variants are assumptions, not an estimate of release latency.

## Reproduction and next gate

1. Fetch Figshare file 25944221 as `station.zip`; verify `INPUTS.sha256`. Obtain the parent raw level mask via the parent protocol, or reproduce the parent JSON mask in a separate local directory. Keep provider payloads and time keys private. Fetch station metadata and three date probes using `SOURCES.tsv`; live provider re-exports may change and should not silently replace these receipts.
2. Run `python audit.py INPUT_DIR PARENT_MASK JOIN.private.json > RESULTS.replay.json`. Compare `RESULTS.json`; run `node verify.mjs RESULTS.json JOIN.private.json` for separate window arithmetic. This independently checks 30 aggregate mask-based counts, not field sensor calibration or an independent raw precipitation dataset. A one-byte archive change is refused.
3. This gate justifies a preregistered **retrospective** matched level-only versus level-plus-Årslev pilot, preferably against persistence with strict train-before-test and event grouping. Support alone says nothing about forecast skill; 2019 is not an external confirmation set. Operational claims require authenticated source and recipient timestamps for both streams and an independently defined physical outcome. No Track A or FY2025 outcomes were accessed.
