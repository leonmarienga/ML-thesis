# California field fire damage: retrospective evidence, not a second funding label

**Finding:** The CAL FIRE DINS archive provides a practical field-inspection route for physical fire-damage research, with a collection break in 2018. A 2018 Camp/Woolsey source comparison demonstrates why estimated exposure, final destruction, and administrative funding must stay separate. Two fires with distinct physical impacts share one declaration here; neither creates an extra independent declaration-level funding observation.

## Field data and the collection break

The public [CAL FIRE DINS service](https://services1.arcgis.com/jUJYIo9tSA7EHvfZ/ArcGIS/rest/services/POSTFIRE_MASTER_DATA_SHARE/FeatureServer) documents inspections since 2013; it reports that the collection of undamaged structures began in 2018. A pre-2018 absence of undamaged records is a selection rule, not evidence of universal damage. Jurisdiction coverage is incomplete and access problems can hide structures. The [California catalog](https://publish.data.ca.gov/dataset/cal-fire-damage-inspection-dins-data) describes the intended footprint as within or no more than 300 ft outside the perimeter; the service describes 100 m. Treat the published specifications separately (300 ft = 91.44 m) and do not impute a common buffer or completeness. DINS uses a rules-based eligible structure definition, not an all-roof or dwelling count. Its thresholds do not necessarily agree with image-based or other provider labels.

## Historical checks

The original [Federal Register DR-4407 notice](https://public-inspection.federalregister.gov/2018-27153.pdf) names November 12, 2018 and includes Butte, Los Angeles and Ventura in initial Individual Assistance and PA debris and emergency categories. [The November 16 FEMA geospatial briefing, page 6](https://content.govdelivery.com/attachments/USDHSFEMA/2018/11/16/file_attachments/1108955/Nov16FiresCoordinationCall.pdf#page=6) preserves two PDC exposure graphics with the same printed November 15, 09:14 PST snapshot, mentions the Camp DINS public view, and shows that inspections were evolving. It does not preserve the original record-level November 15 version or prove the time a decision-maker received it.

| Documentary case | PDC estimated exposure (Nov. 15) | CAL FIRE published incident totals, later |
|---|---:|---:|
| [Camp](https://www.fire.ca.gov/Incidents/2018/11/8/camp-fire) | 37,000 people; 16,000 households | 18,804 structures destroyed; 754 damaged |
| [Woolsey](https://www.fire.ca.gov/incidents/2018/11/8/woolsey-fire/) | 61,000 people; 22,000 households | 1,643 structures destroyed; 364 damaged |

Woolsey's early estimated population and household exposures are larger while Camp's later structural destruction is larger. These are different numerators, spatial scopes and observation times; the Woolsey graphic also labels the Hill Fire, so do not assume the exposure figure applies to the Woolsey perimeter alone. No ratio of destroyed structures to exposed people or households was calculated. No result implies the relative per-building risk or assistance need. A [CAL FIRE historical summary](https://www.fire.ca.gov/-/media/calfire-website/our-impact/fire-statistics/2023_redbook_final.pdf#page=51) instead lists 1,185 Woolsey structures destroyed, 458 fewer than the incident page. [CPUC's investigation](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/safety-and-enforcement-division/investigations-wildfires/sed-investigation-report---woolsey-fire---redacted.pdf#page=3) reports 1,643, corroborating that published total, not explaining the alternate count. Do not average or classify either number as a declared obligation; the definitional or edition difference is unresolved.

The 09:14 snapshot lies roughly 57 h 14 min to 81 h 14 min after an unknown November 12 local declaration instant, so the date alone cannot place it on either side of +72 hours. The November 16 briefing is after +72 hours even allowing the full declaration day, but that is not evidence that none of the underlying products circulated earlier. A release receipt is a separate field. No validated declaration-time or +72 h input was admitted.

## Next experiment gate

Use aggregate-only, exact incident and year queries on DINS (FY2024 or earlier). Count inspected, no damage, inaccessible, unknown, and duplicates, with verified perimeter vintage and physical-method strata; do not retrieve parcel or address details. Treat pre-2018 data as positive-only, not a comparable control, unless an explicit external pre-event roster and matched coverage restore the denominator. For a physical transfer study hold out entire incidents and report domain shift. For FEMA training/evaluation do not split different fires sharing DR-4407 across folds or replicate the declaration funding label per fire. Need dates and common support before any feature or synthetic-training admission. No new model, training, funding records or FY2025 outcomes.

Run `node clock.mjs` to check the fixed documentary timing and numerical contrasts.
