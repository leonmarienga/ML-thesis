# Saint Helena stage reference: datum crosswalk and a measurable vintage difference

**A metadata match is not a value match.** The public NOAA NWPS station record ties SHEC1 to USGS 11456000 and identifies HGIRG observations and HGIFE forecasts. The same API record leaves vertical datum and inundation zero datum unpopulated. USGS distinguishes local gage height (00065) from NAVD88 water-surface elevation (63160); both are in feet. In a bounded February 4, 2024 witness window, later USGS approved elevation minus approved gage height was exactly **191.33 ft** at all 18 slots. Archived HADS stage exceeded approved gage height by exactly **0.07 ft at all 18 slots**. Neither number certifies the stage datum or correction of every historical RVFRN issue.

## Source and limits

- [NOAA NWPS gauge metadata](https://api.water.noaa.gov/nwps/v1/gauges/SHEC1) confirms the crosswalk and stage codes. The [CNRFC station display](https://www.cnrfc.noaa.gov/obsRiver_hc.php?id=SHEC1) labels 195 feet as elevation without specifying a zero datum there. Do not subtract 195 or equate it to a USGS gage-height offset.
- [USGS station details](https://waterdata.usgs.gov/ca/nwis/uv/?PARAmeter_cd=00065%2C00060&site_no=11456000) identify station altitude 191.33 ft NAVD88. [USGS time-series metadata](https://api.waterdata.usgs.gov/ogcapi/v1/collections/time-series-metadata/items?monitoring_location_id=USGS-11456000&limit=50&f=json) identify the single primary instantaneous 00065 and 63160 series; 63160 lists 00065 as its parent. This is not two independent physical observations.
- The reference window is exactly 11:45–16:00 UTC every 15 minutes, bracketing the two observation-time landmarks from the prior [graphical clock audit](../rvf_clock/REPORT.md), before the first matched bulletin forecast. Both approved USGS series have one exact unqualified record per slot. Use the [preserved query URLs](sources.tsv) and exact timestamps. No post-cutoff stage was requested or scored for these comparisons. HADS is the independently clocked but same-gauge USGS01 feed from the [archival bulletin audit](../hads_clock/REPORT.md). For example at 16:00: HADS 6.96 ft, approved gage height 6.89 ft, and approved NAVD88 water level 198.22 ft. At 11:45: 4.30, 4.23 and 195.56 ft, respectively.
- The USGS returned record Last-Modified fields are later than the storm. They are not contemporary availability, a historical correction receipt, or proof why the 0.07-ft difference occurred. Constant offsets in one short interval may reflect processing or datum differences; causes are not identified. Do not adjust every HADS or forecast value by 0.07 ft, treat USGS approved backfills as decision-time observations, or use later observations to tune a correction.

Use 00065 as a **candidate reference** for a prespecified retrospective local-stage assessment; 63160 is explicitly not interchangeable. Before using an issue-time persistence or independent forecast skill claim, verify forecast/observation datum and receipt, freeze independent event selection and exclusion rules, and record product revisions and observation vintage separately. This is a measurement-provenance diagnostic on one already examined episode; there is no forecast score, funding-model change, participant activity, Track A change or access to any of the 143 reserved FY2025 outcomes.

## Reproduce

Five compressed original public JSON responses are bundled in `raw.tar.gz`; `audit.py` verifies their uncompressed SHA-256 identities and the prior pinned HADS receipt. The Python replay uses Decimal arithmetic; a separate Node check joined all three streams using integer hundredths of a foot. Both gave 18/18. No network or dataset beyond this archive and the prior HADS receipt is needed.

```bash
set -o pipefail
sha256sum -c SHA256SUMS
tar -xzf raw.tar.gz
python -I -S audit.py ../hads_clock/receipt.json.gz | cmp - receipt.json
node verify.cjs ../hads_clock/receipt.json.gz | cmp - independent.txt
```
