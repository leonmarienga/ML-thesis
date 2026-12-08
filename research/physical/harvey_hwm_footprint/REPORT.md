# Hurricane Harvey: survey coverage is not a decision-time predictor

**Status:** authentic documentary footprint audit; no model training or validation.

## Scope and sources

[USGS SIR 2018–5070, p. 13, Table 4](https://pubs.usgs.gov/sir/2018/5070/sir20185070.pdf#page=21) gives nine report rows of mapped reach lengths and counts of high-water marks (HWMs) used to generate inundation maps. The CSV transcribes only the waterbody labels and numeric columns, in source order. The coastal row is already an aggregate; reach miles can include tributaries. Do not infer equal-sized, distinct statistical units from the report rows. The linked [USGS data release](https://doi.org/10.5066/F7VH5N3N) documents GIS products; the audit did not open individual marks or map rasters.

The same USGS study reports that crews identified HWMs from 2 September through 5 October 2017, surveyed 2,123 marks to obtain NAVD 88 elevations, and combined some survey elevations to produce 1,258 reported water-surface elevations. Neither count is a denominator for Table 4 without a row-level correspondence. The 19 mapped inundation products document reconstructed maximum extent/depth; they are not synchronized water surfaces or independent witness records for the observations used to build them. The report’s figure legends identify edges limited by mark coverage and some limited by lack of terrain data. Outside a supported map domain, lack of mapped flooding is not evidence of dry land.

## Reproducible footprint result

The nine table rows sum to 452 marks and 1,297 mapped reach miles, not necessarily 452 unique retained survey points. Table-row density ranges from 21.62 marks/100 reach miles (Big Cow Creek) to 82.61 (Cow Bayou), a 3.82-fold difference. The coastal aggregate and San Jacinto group contribute 235/452 marks (52.0%). Pooled density is 34.85 marks/100 miles; assigning equal weight to the report rows yields 39.44 marks/100 miles. This illustrates sensitivity to grouping, not a representative wetness distribution. Re-run with `python audit.py`; it includes grouped subtotal and exact-integer cross-product checks. All nine rows refer to **one event**, so these figures supply no cross-event evidence.

## Admission decision

* **Potential retrospective physical reference:** acquire exact mark version, datum, point quality/uncertainty, independent model prediction and a spatially held-out matching rule before scoring. If evaluating a map or model that assimilated marks, reserve independently sourced or unused observations and keep episode blocks; do not validate against a derivative of the same marks. Compare local depth to local depth, or water elevation to matched vertical-datum elevation, never interchange both.
* **No decision-time feature admitted:** field identification, survey, archive publication, specific version availability and recipient receipt are different. An observation of a flood trace does not specify its crest time, duration or first availability. The documented field collection began after Harvey's August 25 landfall; no record-specific historical release or receipt was established for later cutoffs.
* **No operational, allocation or funding label:** this audit has no road access observation, humanitarian demand, assistance delivery or signed FEMA obligation. No test outcomes, FY2025 records, frozen Track A artifacts or sealed review-edition files changed.

A follow-up should authenticate pre-cutoff gauge vintages for predictive inputs and retain these post-event footprint products only in the separately typed retrospective archive. Use map-domain masks, not zeros, for unsupported locations.
