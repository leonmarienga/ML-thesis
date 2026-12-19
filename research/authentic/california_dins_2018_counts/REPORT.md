# CAL FIRE DINS: scoped Camp–Woolsey inspection counts

**Disposition: retrospective archive only.** Both fires started November 8, 2018, and are part of the same FEMA DR-4407 declaration; they are not two independent funding observations. No funding, observed humanitarian demand, structures outside the archived roster, or FY2025 outcomes were read.

## Acquisition and validation

The [CAL FIRE public POSTFIRE layer](https://services1.arcgis.com/jUJYIo9tSA7EHvfZ/ArcGIS/rest/services/POSTFIRE_MASTER_DATA_SHARE/FeatureServer/0) advertises aggregate statistics and a UTC-based incident-date field. On December 19, 2026 UTC, we used a November 2018 date bound and exact incident names, returning only counts by incident name, number, start-date label, county, and damage grade. Thirteen aggregate cells resulted, all assigned to the two expected incidents and carrying the November 8 midnight UTC date label. A second service query added exact incident numbers and grouped solely by incident; both totals matched. No record-level IDs, addresses, parcel details or geometry were retrieved. The aggregate fields and query parameters are in [aggregate.json](aggregate.json). The service's reported data edit timestamp is January 6, 2026 UTC, not the time these counts became available. The public layer did not expose an inspection or release date among its date fields.

| Selected archive records | Camp | Woolsey |
|---|---:|---:|
| Destroyed | 18,804 | 1,643 |
| Major | 27 | 62 |
| Minor | 101 | 66 |
| Affected | 626 | 236 |
| No Damage | 4,066 | No row |
| Total | 23,624 | 2,007 |

Camp is Butte County only. Woolsey has 1,712 Los Angeles and 295 Ventura rows. No Inaccessible or null grade cell was returned for either selected incident. The table reproduces both damage totals (754/364) and both destruction totals in the [Camp](https://www.fire.ca.gov/incidents/2018/11/8/camp-fire) and [Woolsey](https://www.fire.ca.gov/incidents/2018/11/8/woolsey-fire/) incident summaries; the same agency may use overlapping sources. Agreement does not explain the [Redbook](https://www.fire.ca.gov/-/media/calfire-website/our-impact/fire-statistics/2023_redbook_final.pdf#page=51)'s 1,185 Woolsey destroyed structures, or authenticate the coverage of either roster.

## Interpretation for methodology and results

The Camp archive includes thousands of undamaged rows; the Woolsey archive here exactly equals the damaged-plus-destroyed total, with no No Damage group. This is **not** evidence that every structure exposed in Woolsey was damaged. Without a matched independently defined exposure roster and source-edition coverage for each fire, archive denominators are not comparable. For illustration only, the raw record shares are 79.60% and 81.86% destroyed. Holding all existing records fixed, adding 58 hypothetical undamaged Woolsey records would reverse that ranking; 57 would not. This is an arithmetic stress test, not imputation or an estimate. No rate admitted to a model, no publication/receipt clock authenticated, no destruction counts substituted for dollar obligations or for need. The [prior clock gate](../california_dins_2018_clock_gate/REPORT.md) remains in force.

Reproduce offline with `python3 verify.py` (standard library). The script independently sums the observed groups in SQLite and checks the reversal by exact fractions. The JSON is a sorted-in-report transcription of selected server attributes and separate totals, not the complete HTTP response.
