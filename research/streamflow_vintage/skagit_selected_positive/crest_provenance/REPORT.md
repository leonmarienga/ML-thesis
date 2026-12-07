# Skagit peak provenance: qualified gage height versus surveyed elevation

The [previous fixed-window analysis](../stage_result/REPORT.md) is unchanged. This provenance check reconciles the water-year peak product with the continuous archive and the county-commissioned survey. It does not infer warning skill, repair an instrument, reproduce public receipt or construct a new crest.

## A match across two USGS products, with the same equipment flag

The [USGS Peaks API](PEAK.url) returned two rows for station **12200500**, water year **2022**. Both identify **16 November 2021 at 11:43 UTC**: discharge **127,000 ft³/s** (EQUIP, REGULATED) and local gage height **36.99 ft** (EQUIP). The latter exactly matches the frozen continuous row which the preceding analysis excluded under its unqualified-only rule. Independent sources should not be counted twice: the two USGS products share the same value, clock and qualifier for that stage. The earlier continuous maximum of **36.87 ft** is still the highest admitted sample under the fixed rule, not the highest physical water surface.

The first date-interval syntax was rejected by the endpoint (HTTP 400), so the successful query used its explicit water-year field. Only the desired two 2022 peak-product rows were returned. Both exact responses and their URLs and headers are preserved.

## Event-specific cross-reference, not a replacement observation

The [USGS station note](https://waterdata.usgs.gov/nwis/uv?legacy=1&site_no=12200500) gives **+3.80 ft** for expressing local gage height as NAVD 1988 water-surface elevation. Applying it to the qualified 36.99 ft gives **40.79 ft NAVD88**, the figure in Tables 1.1 and 3.1 of the [10 March 2022 high-water-mark survey](https://classic.skagitcountywa.gov/PublicWorksNaturalResourcesManagement/Documents/20220310_NHC_2002084_Post-Nov2021_Flood_HWM_Inventory_Skagit_River_Memo_R0.pdf). Its 03:43 PST clock is the same 11:43 UTC, and its discharge agrees. The memo attributes those peak quantities to USGS; this is a cross-reference at the incident peak, not independent replication or a historical calibration certificate for each crossing timestamp.

The field team separately measured 40.63 and 40.82 ft NAVD88 at a debris and wash line near the gauge, respectively −0.16 and +0.03 ft relative to the memo's reference. A stake about 890 feet downstream was 40.42 ft NAVD88 (−0.37 ft). Those marks corroborate the elevation scale locally but are post-event spatial indicators, not gauge-time readings. They neither fill the two native archive gaps nor turn the EQUIP reading into an unqualified observation. The source does not establish the failure's exact onset, duration or cause.

NOAA's [MVEW1 recent-crest listing](https://water.noaa.gov/gauges/mvew1) separately marks **37.32 ft** on 16 November as provisional. That figure exceeds the qualified USGS stage by **0.33 ft**; the clock, derivation and link between those products remain unresolved. Do not average the figures, substitute either for a missing timestamp, interpret 40.79 ft as local stage, or equate any crest record with the threshold-crossing time or receipt of a warning.

## Replay and limits

The two county memo tables were visually checked. The datum note was visible in the indexed USGS source representation. Direct retrieval of the county PDF and primary station page did not return usable bytes (503 and 202, respectively), so neither publication is redistributed; the pinned links and numerical transcription are in [SOURCES.tsv](SOURCES.tsv) and [MEMO_VALUES.tsv](MEMO_VALUES.tsv). The script checks scope, device qualifier, the exact underlying continuous row, datum arithmetic, high-water mark residuals, and clock conversion of the reported gauge peak, not an authored warning lead.

From the study root, extract the pinned stage archive under an empty directory and then run:

```sh
mkdir crest-stage
tar -xJf stage_result/USGS_EXACT.tar.xz -C crest-stage
cd crest_provenance
sha256sum -c SHA256SUMS
python -I -S -B verify.py ../crest-stage/stage_captures ../stage_result/STAGE_RESULT.json | cmp - CHECK.json
node verify.cjs | cmp - INDEPENDENT_CHECK.json
```

Frozen Track A, the FY2025 outcome embargo, all original stage inputs and the sealed review files are unchanged.
