# Washita ’92: archival daily rainfall and stream discharge

**Disposition:** Admit as a retrospective daily-scale development fixture, not as decision-time data, a subdaily runoff validation set, or an independent test after this inspection.

## Source and scope

The USDA Agricultural Research Service field report, [Chapter III, Hydrology](https://www.ars.usda.gov/ARSUserFiles/80420510/SoilMoistureProgram/chap3.pdf), publishes daily rainfall depths in Table III-1 and daily mean discharge in Table III-2. The extraction covers the contiguous printed May 16–June 30, 1992 table, using rain gages 122 and 150 because the source itself pairs them in Figure III-1. Use their station readings separately, not as areal rainfall. Transcribed values are tabular observations, not a digitization of the plotted line. There are 46 date labels, 92 point rainfall values and 91 flow values. The blank for station 521 on May 16 remains missing; it is not zero and the 22 cfs in that row belongs to station 526. Discharge values are published daily means in cubic feet per second.

The discharge station numbering is from the USDA report and must not be replaced by text matching. The [USDA flow catalog](https://catalog.data.gov/dataset/little-washita-river-experimental-watershed-oklahoma-flow) links ARS 526 to [USGS 07327447](https://waterdata.usgs.gov/ok/nwis/uv/?agency_cd=USGS&site_no=07327447) installed at that site in 1992; the catalog's archival 1961–1985 extent alone would not establish overlap with this campaign. USDA distinguishes ARS 522 from 526 and connects 522 to [07327490](https://waterdata.usgs.gov/monitoring-location/USGS-07327490), which should not be substituted for the report's 521. East of Ninnekah [07327550](https://waterdata.usgs.gov/ok/nwis/uv/?agency_cd=USGS&site_no=07327550) is the first candidate for a separate station/epoch and numeric overlap check, not an authenticated linkage in this fixture. No independent USGS series downloaded, no UTC offset or cutoff imputed, no area used for normalization.

## Reproducible checks

Run `python3 -I summarize.py` and compare stdout to `summary.json`. The fixed no-fit comparator is the previous *printed daily mean*, scored for both stations on the same 44 date pairs (May 18–June 30). This is a retrospective persistence reference, not a claim the preceding figure was available at forecast issue time.

| Quantity | 521 | 526 |
|:--|--:|--:|
| Maximum daily mean (June 6), cfs | 1,110 | 425 |
| Common-pair persistence MAE, cfs | 96.00 | 44.41 |
| Common-pair median absolute error, cfs | 33.0 | 17.5 |
| Error from the two largest individual changes | 40.03% | 33.01% |
| June 10 → June 18 daily mean, cfs | 237 → 81 | 67 → 27 |

Both rain gages report zero over June 10–18, but the river continued flowing. That is compatible with catchment storage/lag and unobserved inputs, not evidence for a particular infiltration model. On June 28 the two gauges report 63.8 and 59.2 mm; the largest daily mean of the June 28–30 excerpt falls on June 29 at 521 but on June 28 at 526. This is a difference in **printed daily maxima**, not an estimate of travel time or of subdaily peak flow. The gauges are in the same watershed and cannot be counted as independent disasters. The two rainfall sums (225.8 and 253.3 mm) are station summaries, not spatial coverage weights. Large observed changes are a material part of daily error; do not use the overall mean without reporting wet-period performance separately.

## Next admission gate

1. Retrieve exact historical daily and instantaneous station series where available; match station/epoch, day definition, units, quality flags and printed overlapping values before using additional resolution.
2. Establish how missingness, basin coverage and rain-day definitions were handled. Use antecedent feature windows only with documented clocks; never infer minute-by-minute rainfall from daily totals.
3. Use this already examined campaign for development only. Freeze endpoint and comparator, then score a genuinely unexamined catchment or time-separated episode after its own provenance check. Do not transfer fictional SWMM peaks into field discharge, funding obligations, or humanitarian effectiveness. No model fit, FEMA records, FY2025 outcomes, or participant data used here.
