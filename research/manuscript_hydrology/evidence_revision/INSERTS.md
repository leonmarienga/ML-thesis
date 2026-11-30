<!-- CONTENTS -->
- [Appendix K Archived Saint Helena forecasts and clean replay scope](#appendix-k-archived-saint-helena-forecasts-and-clean-replay-scope)

<!-- TABLES -->
- **T21.** Archived Saint Helena discharge: deterministic and ensemble point errors

<!-- METHODS -->
### 3.8 Same-gauge archived forecast diagnostic

A separate diagnostic compared archived California-Nevada River Forecast Center (CNRFC) deterministic and ensemble discharge at Saint Helena, California, with USGS station 11456000 (parameter 00060). The retrieval roster fixed three previously documented regional storms and two nominal valid leads, +24 and +48 hours from each 12 UTC cycle. The scoring protocol fixed the exact join keys, flow convention, exclusion rules and summaries before the scoring inputs were opened. Archived point code SHEC1 uses QINE, the export's flow field. Model values in thousands of cubic feet per second were converted to cubic feet per second before comparison. Only exact timestamp matches approved by USGS, without a supplied qualifier, entered both methods. No interpolation or gauge substitution was allowed. We summarized each episode's two absolute errors, then weighted the eligible episode means equally. The ensemble median was treated as a point prediction; the central 80% span was tallied descriptively. Object modification and nominal cycle times were recorded separately from verified first release, which was unavailable for these copies. No fitting or transfer into the funding model was attempted.

<!-- RESULTS -->
### 4.8 Archived Saint Helena point errors and ensemble spread

All six exact observation hours met the recorded eligibility rule. Deterministic discharge had lower absolute error than the ensemble median at every hour, but both underestimated discharge at every hour. Five of six approved values fell within the central 80% span. Table T21 reports errors without combining them with the NWM comparison, which used different cases, a different product and m³/s.

**Table T21.** Point MAE (cfs) and empirical inclusion in the central 80% ensemble span on the fixed Saint Helena sample. The two-hour summaries are equally weighted across episodes.

| Nominal cycle (12 UTC) | Valid hours | Deterministic MAE | Ensemble median MAE | Inside span |
| --- | ---: | ---: | ---: | ---: |
| February 26, 2019 | 2 | 1,134.51 | 1,926.75 | 1/2 |
| January 9, 2023 | 2 | 64.45 | 105.41 | 2/2 |
| February 4, 2024 | 2 | 419.02 | 544.83 | 2/2 |
| All episodes | 6 | 539.33 | 859.00 | 5/6 |
| Fixed 2023/24 subset | 4 | 241.73 | 325.12 | 4/4 |

Both 2019 archive objects were modified after both observation times; even the earlier 2023/24 modification times do not prove when those forecasts were available. An independent decimal-arithmetic replay checked the six values against the same nine pinned input objects. This establishes calculation provenance, not independent forecast validation.

<!-- DISCUSSION -->
### 5.2 What the archived forecast comparison reproduces

The result shows a point-error disadvantage for the ensemble median in six selected storm hours, not for the full probabilistic product. A central span can include a gauge value even when its center underestimates flow. The inclusion count is not evidence of calibration, and the common forecast provider and prior knowledge of storm summaries preclude a claim of blind validation. The retrospective NWM results and the CNRFC archive address different questions and should not be pooled. A prospective study would require independently selected episodes, original issue and receipt evidence, operational observation vintages at the forecast cutoff, and a proper probabilistic score. Current HEFS guidance distinguishes regulated hourly 30-day exports from daily 365-day exports that omit regulation effects; this prevents treating those products as interchangeable but does not independently establish the historical processing or release time of a particular file.

Computational precision also limits a reproducibility claim. Two targeted replays resolved numerical drift under the original NumPy CPU feature mask without changing the declared comparison rules. That evidence supports reproduction of the affected objects, not fresh independent predictive validation. The exact delivered review ZIP also passed a clean reader-side audit, but its six funding notebook cells replay archived results from separately staged evidence. Neither check is a clean retraining of all thesis models.

<!-- APPENDIX -->
## Appendix K Archived Saint Helena forecasts and clean replay scope

- [CNRFC acquisition report and clock audit](https://github.com/leonmarienga/ML-thesis/blob/670fcf69f1b4874b4ef9e7f87c296578dc5ae296/research/streamflow_vintage/cnrfc_napa_cohort/REPORT.md); [locked scoring protocol](https://github.com/leonmarienga/ML-thesis/blob/cb6a7c94a7ecfd94008ddb7684e20694b8c013d9/research/streamflow_vintage/cnrfc_napa_cohort/SCORE_PROTOCOL.md); [scored report, exact sample ledger and independent recomputation](https://github.com/leonmarienga/ML-thesis/blob/0b554b6d84f66f96eed4c82efb5727e1aea03094/research/streamflow_vintage/cnrfc_napa_cohort/SCORE_RESULTS.md).
- [USGS Saint Helena station 11456000](https://waterdata.usgs.gov/ca/nwis/uv/?site_no=11456000); [CNRFC HEFS technical guide, §8](https://www.cnrfc.noaa.gov/documentation/hefsAtCnrfc.pdf), retrieved revision dated 13 October 2026, document SHA-256 `f74559e616e1342ed3e3d9a17bdd4930dbeef424293e796b2e3f1cc6a7901824`. The later guide describes products, not historic dissemination receipts.
- [Batch 5 targeted CPU-dispatch replay](https://github.com/leonmarienga/ML-thesis/blob/6a57bebc49e2d3f50860ef14bb5b109136cecde8/research/reproducibility/batch5_numpy_dispatch/REPORT.md) recovered exact decompressed output for four affected ablation tables under the originally declared CPU mask. [Batch 11 targeted CPU-dispatch replay](https://github.com/leonmarienga/ML-thesis/blob/73a4f395fb63b88d98e56435e55e9402c3867c28/research/reproducibility/batch11_numpy_dispatch/REPORT.md) recovered the exact inner-selection table with the same mask and did not relax numeric tolerances. This does not close the [separate archived FY2022 router probability gate](https://github.com/leonmarienga/ML-thesis/blob/786ef3d49f1e61149a9a24be6017ed6eb0b414ed/research/funding_rl/router_dispatch/REPORT.md).
- [Clean reader-side rehearsal of the delivered ZIP](https://github.com/leonmarienga/ML-thesis/blob/549f8eb99f02dc95c332471a983026fca9040f1e/research/manuscript_hydrology/reader_release/REPORT.md): clean offline viewer, exact archive identity, six isolated Python code cells against 56 pinned evidence files plus the catalog and verifier. This is a replay of archived calculations, not end-to-end model fitting or a Jupyter server test.

No result in this revision authorizes operational flood alerts, a funding model promotion or a claim about humanitarian needs, logistics effectiveness or human participants. Frozen Track A and all 143 FY2025 outcomes remained untouched.
