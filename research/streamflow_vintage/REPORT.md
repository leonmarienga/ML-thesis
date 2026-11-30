# August 2016 Louisiana flood: streamflow vintage and reach linkage

**Study type:** targeted authentic-source audit, not a model evaluation, hazard forecast or decision-time verification. The 16 stations are all station rows in the August panel of Table 3 of the [2017 USGS flood investigation](https://pubs.usgs.gov/publication/sir20175005), identified as provisional by the report. An exploratory read identified Denham Springs before the audit; do not treat these stations as a random sample. The inputs contain no FEMA allocation or funding outcomes.

## Observation vintage

- Queried the [USGS WDFN Peaks API](https://api.waterdata.usgs.gov/docs/ogcapi/migration/) for water year 2016 and exactly one listed station per request on 30 November 2026. All 16 requests returned complete enumerated JSON responses. Do not confuse an annual peak with the event maximum, or stage with discharge. A date equality gate allows an amount comparison, but is not proof of identical sub-day time or estimation method.
- Only **9 of 16** station records matched the provisional flood discharge date; seven were not compared numerically, including one whose annual peak was in March. Seven of the nine same-day amounts matched. Denham Springs **07378500** was **205,000 ft³/s** in the provisional 2017 report and **266,000 ft³/s** in [the 2019 report, Table 1](https://pubs.usgs.gov/publication/sir20195028) and current API, all dated 14 August 2016. Difference from the provisional value: **+61,000 ft³/s (+29.76%; +1,727.33 m³/s)**. The smaller same-day difference was −100 ft³/s at 08012150. One same-day matching discharge at 07380120 is tagged estimated.
- Five stations returned multiple stage records; some dates differed while some tied within day. The qualifiers distinguish highest stage from stage associated with maximum discharge; do not flatten, pick the first row or compare those five numerically. Seven uniquely comparable same-day stage slots included two differing values. Both discharge and stage had dates without an exact verified decision-time release clock. API last modification is not proof of first public release or the date of a substantive revision.
- The 2017 and 2019 PDF tables were verified against publisher-indexed content; direct downloads in this environment returned 403. The repository retains quantitative table transcriptions and cites the dated documents, but does not claim a downloaded PDF hash, a calculated stage-discharge revision date, or the underlying 2016 reporting vintage.

## Physics archive gate

The [official NOAA NWM v3 retrospective archive](https://registry.opendata.aws/nwm-archive/) is a retrospective WRF-Hydro simulation forced by retrospective meteorology and does not assimilate observed streamflow in the retrospective runs. It is not archived as-issued forecasting guidance. Ten of the 16 provisional roster stations mapped to a unique exact gage ID in the model's own retained coordinates; six lacked an exact archive key and were not snapped to the nearest reach. Independent [NOAA NWPS metadata](https://api.water.noaa.gov/nwps/v1/docs/) agreed with archive identities for the two inspected stations: Denham Springs (07378500, reach 18990204) and Olive Branch (07377500, reach 18988724). Both fall in feature chunk 65. This shows feasibility of a subsequent physically meaningful match, not validation of the reach hydraulics, decision-time data, forecasting skill, or thesis prediction improvement. No NWM flow-value chunk was read.

## Reproduction

Extract only the retained 16 JSON API receipts in `usgs_peak_api_responses.tar.gz` to the `fetched` directory. Use the two source-table extracts and:

    python -I -S audit.py provisional_2017_table3.csv provisional_2019_denham.csv fetched rebuilt
    cmp comparison.csv rebuilt/comparison.csv
    cmp summary.json rebuilt/summary.json

The two local audits (clean standard Python mode and optimized mode) were byte-identical. Independent checks reconciled all 16 raw response hashes, the two same-day discharge deltas and all five multi-record stages. The first parser incorrectly expected one row per station/water-year parameter and stopped; the corrected parser retains every competing stage observation and abstains rather than picking a favorable row. JSON receipts are the exact retrieved responses, not stable API replay promises.

For coordinates-only replay, download the three immutable identities from [crosswalk.json](crosswalk.json) under names `nwm-zmetadata.json`, `nwm-gage_id.zst`, `nwm-feature_id.zst`, plus the two exact NWPS responses under `nwps-07378500.json` and `nwps-07377500.json` if available. Compare hashes independently before replay. Use NumPy 2.3.5 and zstandard 0.25.0 to run:

    python crosswalk.py provisional_2017_table3.csv . rebuilt-crosswalk.json

If either live metadata payload has changed, compare only the scoped identities and do not claim exact bytes. No reserved FY2025 data or frozen research files were accessed or modified.
