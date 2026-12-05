# Authentic tornado survey revisions: a database snapshot is not a public warning

**RQ2/RQ4.** This audit uses NOAA's public [NWS Damage Assessment Toolkit line layer](https://services.dat.noaa.gov/arcgis/rest/services/nws_damageassessmenttoolkit/DamageViewer/FeatureServer/1) for the December 10–11, 2021 outbreak. It compares exact present-day and historical database representations, not field survey accuracy, storm-warning skill or agency receipt. Here an outbreak-level holdout is safer than splitting neighboring tracks, offices or county segments. There are no funding or beneficiary observations.

## Current cohort discovery and historical version retrieval

Restrict line records to stormdate from December 10 12:00 UTC through (exclusive) December 12 00:00 UTC and offices PAH, LMK and MEG. Exact equality against the three full office strings returns **33**; exact token membership within a comma-separated office value returns **36**. Independent count queries agree. The missed rows include the selected main western Kentucky line (1290283, office field LMK,MEG,PAH), Newbern–Elkton (1293083), and a Monroe line (1287483). An alternate name/length/location and date query found the two long lines without conditioning on office. Do not assume all DAT layers, all offices, or the full outbreak are represented here. Historical office predicates can miss records too: the same current office fields are null in several snapshots.

The layer advertises `supportsQueryWithHistoricMoment`. The three fixed IDs below were selected from current records; `historicMoment` retrieves their historical database representation by ID without backfilling present-day office metadata. Each dated request uses UTC midnight. The third line is Craighead–Obion, a different track from the western Kentucky line under the [NWS joint assessment](https://www.weather.gov/media/publications/assessments/NWS_Joint_Regional_Service_Assessment_Dec_10-11_2021.pdf), PDF p59. Separate tornado tracks do not make these independent outbreaks.

| Snapshot (UTC) | Western Kentucky 1290283 | Newbern–Elkton 1293083 | Craighead–Obion 1326700 |
| --- | ---: | ---: | ---: |
| 2021-12-12 | not returned | not returned | not returned |
| 2021-12-17 | 165.6503 | not returned | not returned |
| 2022-01-01 | 165.5963 | 122.9058 | 81.2371 |
| 2022-03-01 | 165.5963 | 122.9172 | 81.2371 |
| 2024-01-01 | 165.5963 | 122.9172 | 81.2798 |
| Current capture (2026-12-05 scheduled audit) | 165.5963 | 122.9172 | 81.5822 |

Values are the line's stored `length` attribute, not computed geometric distances. The [Louisville event page](https://www.weather.gov/lmk/December112021Tornadoes) reports 165.7 miles for the western Kentucky path; the regional assessment lists 165.6 miles. Those round consistently with different returned western Kentucky attributes without proving that either publication used the corresponding database export. For the distinct Craighead–Obion line, the regional assessment lists 80.3 miles while the DAT lengths above differ; do not silently substitute or average sources. [NCEI's FAQ](https://www.ncei.noaa.gov/access/storm-events-database/faq) separately explains that Storm Events uses county/state segments; no NCEI rows were joined.

## Keep event, database and dissemination clocks separate

In the current 36-row capture, all 36 `stormdate` values precede the first checked cutoff (December 11 12:00 UTC), but none of the current creation timestamps does. By December 17 00:00 UTC, 21 current creation timestamps precede the cutoff, but zero current last-edit times do. These are not historic row counts. In particular, Newbern–Elkton carries a December 15 creation date in its current row but does not appear in the December 17 historical ID response. Even matching a historical snapshot cannot establish first public delivery or existence in another system.

NWS [2020 change notice](https://www.weather.gov/media/notification/pdf2/scn20-107dat.pdf) documents an upgrade to an existing viewer and GIS service. Its [2022 operational notice](https://www.weather.gov/media/notification/pdf2/scn22-84_damage_assessment_toolkit.pdf) describes release after quality control and is not proof that no 2021 viewer or notice existed. No public first-availability or recipient clock was found for these archived line versions. Treat the lengths and ratings as post-event reconstruction only, never as issue-time severity features without verified release evidence. No physical scores, resource effect or model promotion. Frozen Track A and the FY2025 embargo are untouched.

## Reproduce

`HISTORY_RAW.json` stores the six actual projected API responses byte-exact in base64 with no reviewer or damage-count fields requested. `python -I -B replay.py | cmp HISTORY.tsv` decodes and hash-checks these bytes, then reconstructs 18 version-by-ID cells. For the full local capture, run the same tool with its folder as the argument. The request scripts specify fixed filters and projections; re-running live capture can yield different bytes. Primary captures, query JSON and both count responses are pinned in `CAPTURE_SHA256.txt`; other originals are not mirrored. A changed historic response is refused before output. No interpretation as an original operational replay.
