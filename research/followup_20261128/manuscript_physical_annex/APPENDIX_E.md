## Appendix E Retrospective physical records and decision-time provenance

### E.1 Archived Canadian wildfire growth

The Canadian Fire Spread Dataset (CFSDS) derives spatially interpolated progression from satellite detections and final perimeters. The archived v1.1 daily summaries were used for two retrospective comparisons, not treated as measurements available at the time of an incident. The [constant-speed trial](https://github.com/leonmarienga/ML-thesis/tree/638f8419f8ca655d082a2699b696ca929f9ac18c/research/followup_20261128/cfsds_radial_growth) projected a fixed next-day increment in equivalent-circle radius, using two lagged cumulative areas and no fitting. The [damping comparison](https://github.com/leonmarienga/ML-thesis/tree/ae8f78d4b795a5d2ad4647ddad454c2e20bc3505/cfsds_damping) trained on 2013–2017; 2018–2019 were descriptive, and the 2020–2022 archive seasons were held separately. It compared age-binned real-data shrinkage of yesterday's growth, a real-data radial damping model and a radial model that replaced one quarter of its fitting objective with error on simulated damping draws. That simulation used training states only. Both trials required same-fire consecutive calendar dates and adjacent growth to agree with cumulative-area changes to 0.01 ha. These design choices do not authenticate a decision-time feature.

**Table T13.** Mean absolute error (MAE, hectares) averaged first within fire and then equally across qualifying fires. The challenger is fixed constant radial speed in 2023–2024 and the synthetic-prior radial model in 2020–2022. The two trials have different seasons and no pooled performance claim.

| Study and year | Fires | Days | Persistence | Real area shrinkage | Real radial | Tested challenger |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Constant speed: 2023 | 582 | 14,098 | 596.86 | n/a | n/a | 714.76 |
| Constant speed: 2024 | 340 | 7,637 | 528.08 | n/a | n/a | 728.98 |
| Synthetic prior: 2020 | 24 | 149 | 1082.80 | 999.23 | 961.58 | 960.91 |
| Synthetic prior: 2021 | 371 | 6,194 | 425.05 | 362.48 | 373.27 | 395.55 |
| Synthetic prior: 2022 | 241 | 4,207 | 351.94 | 314.42 | 317.71 | 334.05 |

The constant-speed challenger was worse than persistence in both seasons. The synthetic-prior challenger reduced error versus unshrunk persistence in all three years but failed its predeclared comparisons against the closer real-data alternatives. The conditional paired 95% fire-bootstrap intervals for synthetic minus real-only radial MAE were 2020: [-96.15, +97.96]; 2021: [6.88, +37.90]; 2022: [2.69, +30.77]. Neither analysis validates a prospective forecast.

A post-result [transition audit](https://github.com/leonmarienga/ML-thesis/blob/ae8f78d4b795a5d2ad4647ddad454c2e20bc3505/cfsds_damping/restart-audit.json) found 47, 904, 519 mapped zero-to-positive transitions in 2020–2022, respectively. Every transition failed the target-side reconciliation rule, including some that also failed on the preceding day. In the separately checked development seasons, all zero rows immediately preceding a mapped restart carried its later cumulative total: 429/429 transition sequences in 2018 and 187/187 in 2019 among sequences with an earlier positive observation. The [field audit](https://github.com/leonmarienga/ML-thesis/tree/655e5de024a4c3bc78ca14b4692428005db4ef07/cfsds_damping) therefore excludes that derived cumulative field as a verified earlier input. This does not establish the updated archive's exact preprocessing instructions. An alternative data source would need to establish at-date observation values, handle explicit zeros and gaps separately, and evaluate restarts on a fresh cohort.

### E.2 Archived tropical-cyclone forecast/advisories

The [39-cutoff feasibility audit](https://github.com/leonmarienga/ML-thesis/tree/5205fa05169de0e42489e34ba8c401aa87b474f4/nhc_as_issued) locked 13 storms and retrospective landfall origins, then examined +24, +48 and +72 hour cutoffs. The latest NOAA forecast/advisory indexed within the preceding 12 hours was nominated. The audit compared the same storm, advisory number and full bulletin body across the NOAA Web and Iowa Environmental Mesonet (IEM) archives. It distinguished model initialization, declared issue and WMO header times instead of treating them as interchangeable. A declared issue or WMO time is still not a timestamp of when an independent person received the exact version.

**Table T14.** Status of the 39 fixed cutoffs. Each row has 13 cases. Header times outside the tolerance were 16–27 minutes earlier than the nominal issue; they are not demonstrated late public deliveries.

| Cutoff | Supported clocks | No recent edition | Outside clock tolerance | Inventory incomplete | KNHC identity unmatched |
| --- | ---: | ---: | ---: | ---: | ---: |
| +24 hours | 6 | 0 | 6 | 0 | 1 |
| +48 hours | 3 | 8 | 1 | 1 | 0 |
| +72 hours | 2 | 8 | 2 | 1 | 0 |

An out-of-cohort Dorian correction shared nominal 15:00 UTC with its earlier edition but had distinct WMO header clocks (14:53 and 15:03) and a changed body. A [separate four-storm extraction check](https://github.com/leonmarienga/ML-thesis/tree/a3bc617991f5c2d732b417ff8ef76d786747d4cc/nhc_handoff_fixtures) passed 6/8 forecast/advisory fixtures. The Florence correction independently showed mismatched version counts under a nominal IEM key, even with both headers before nominal. The other exception, Ophelia .012, had an official Weather Prediction Center (WPC) forecast/advisory but no matching raw IEM bulletin in the queried window. An earlier targeted Helene check verified an exact WPC body against an archived IEM bulletin but did not recode the 39-cutoff cohort. These are acquisition and version-control results. No funding label, humanitarian delivery outcome or protected fiscal year was used.

### E.3 Source notes
- Barber, Q. E., Jain, P., Whitman, E., Thompson, D. K., Guindon, L., Parks, S. A., Wang, X., Hethcoat, M. G., & Parisien, M.-A. (2024). The Canadian Fire Spread Dataset. *Scientific Data, 11*, Article 764. https://doi.org/10.1038/s41597-024-03436-4. Publisher data and update archive: https://doi.org/10.17605/OSF.IO/F48RY.
- National Hurricane Center. *2017 Hurricane Season forecast verification report*. https://www.nhc.noaa.gov/verification/pdfs/Verification_2017.pdf. Official archive and product overview: https://www.nhc.noaa.gov/data/.
- National Weather Service. (2023). *Service Change Notice 23-18: Operational WPC tropical cyclone text products*. https://www.weather.gov/media/notification/pdf_2023_24/scn23-18_wpc_tropical_text_products_t2o.pdf.
- Iowa Environmental Mesonet. (2020). *NWS Text back to 1983*. https://mesonet.agron.iastate.edu/onsite/news.phtml?id=1408.
