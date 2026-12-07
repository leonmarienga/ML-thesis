@@ ## Chapter 4 Results
### 3.21 Fixed rainfall support, accounting vintages and durable review

The [Ahero archive comparison](https://github.com/leonmarienga/ML-thesis/blob/44bff24dd4b39a1ab9b58057d9e2a5c9ad2d1390/research/authentic/ahero_sampling_support/rain_archive/REPORT.md) uses one retrospectively selected March 2026 flood episode. Before reading rainfall values, fix the native drainage mask around a modeled outlet near Ahero Bridge, the nominal March 18 and 19 forecast cycles, and their March 21 and 22 valid-date labels. Weight each precipitation cell by its intersection area with the same 2,956.09 km² footprint. Compare the daily values and sum across the two days only when all eight rasters cover that footprint. The footprint is a modeled proxy, not a surveyed basin boundary or a measurement of river stage. The final satellite-disaggregated (SAT) and reanalysis-disaggregated (RNL) references distribute the same five-day total differently, so they are sensitivity references rather than independent ground truths.

The [release-clock screen](https://github.com/leonmarienga/ML-thesis/blob/c6c26f7b666798240ba6db2f26aa937c1b499e9b/research/authentic/ahero_sampling_support/issue_clocks/REPORT.md) separates forecast cycle and valid date from original publication. Admit decision-time availability only when the exact version and forecast surface can be linked to an independently timed receipt or publication. Similarly, for historical funding, record the reporting date, signed action date and posting or revision date separately. An obligation comparable to the thesis endpoint requires authenticated declaration, assignment and action identifiers together with a complete signed posting history through the fixed horizon. A later report about a prior event is not a substitute for either clock.

The new RQ5 fixture exercises a single two-zone decision with a fixed clock, the pinned scorer, and independent unaided and hybrid contexts. The [SQLite adapter](https://github.com/leonmarienga/ML-thesis/blob/91719b5b28074e1ed53d3fc1920c063a14436d1c/research/followup_20261128/rq5_storage_gate/REPORT.md) commits a scored or unscored outcome together with the associated write receipt when there is one. A repeated write with the same case, request ID and canonical payload returns its previous status; a different payload for that ID is refused. The [in-process request harness](https://github.com/leonmarienga/ML-thesis/blob/adbc693581f7d60c60cb338f8efdf30cbfc3606b/research/followup_20261128/rq5_storage_app/REPORT.md) checks the phase and advice boundary. An isolated Chromium client then sends the same requests through that handler, with elapsed time and fictional arm supplied by the harness rather than by the page.

@@ ## Chapter 5 Discussion and limitations
### 4.21 Reference sensitivity, dated ledgers and reproducible review

The Ahero panel admitted the eight exact fields over the complete fixed footprint (Table T23). Both archived cycles were below both final references on March 22. Moving to the later archived cycle reduced the absolute two-day difference to SAT from 23.10 to 14.93 mm, but increased it against RNL from 2.47 to 5.70 mm. The later field was below SAT and above RNL. The final reference surfaces share their five-day total by construction (Climate Hazards Center, n.d.); the result is a one-episode dependence on reference choice, not a measured forecast improvement.

**Table T23.** Area-weighted archived and reference rainfall on the Ahero bridge-proxy catchment, by date label (mm). Totals were computed before rounding. The forecast dates are nominal cycles, not verified public release times.

| Field | 21 March 2026 | 22 March 2026 | Two-day total |
| --- | ---: | ---: | ---: |
| CHIRPS3-GEFS, nominal 18 March | 25.64 | 19.00 | 44.64 |
| CHIRPS3-GEFS, nominal 19 March | 30.09 | 22.72 | 52.81 |
| Final CHIRPS3 SAT | 29.29 | 38.45 | 67.74 |
| Final CHIRPS3 RNL | 22.81 | 24.30 | 47.11 |

The provider dates the default Early Estimates transition to October 2025, distinct from the July 2026 retirement of legacy CHIRPS2-GEFS production (Climate Hazards Center, n.d.). An April report used CHIRPS3-GEFS for a different regional anomaly window (GEOGLAM, 2026, Figure 1). That documents use before July, not release of any of the four Ahero forecasts. Their surviving copies have later archive modifications; no original object-level availability was authenticated.

The [Katrina accounting screen](https://github.com/leonmarienga/ML-thesis/blob/53cbdd4303094c54159c6e14a9194317bea78b2a/research/funding_rl/gao_2005_vintages/REPORT.md) verified 23 published quantities but admitted no signed declaration-level outcome. Rounded FEMA assignment totals for the Department of Defense fell in the reported vintages while those for the Army Corps of Engineers rose. On 5 April 2006, $481 million denoted one measure of obligations incurred by the Department of Defense and a different, broader reimbursement measure in the same audit (U.S. Government Accountability Office, 2006, pp. 13–16). A missing performer record or zero approved reimbursement was not a signed obligation zero. The fixed 20× candidate was not rescored or promoted.

In each storage race, eight worker attempts left at most one final decision and one final receipt. An interruption before commit left neither; an interruption after commit preserved both. The request-layer replay checked 39 public responses, including exact retries, refused conflicts, and advice limited to eligible hybrid review. The [Chromium reviewer replay](https://github.com/leonmarienga/ML-thesis/blob/09b969194d82306243869f6a7e5c22ce0a7a3a87/research/followup_20261128/rq5_storage_viewer/REPORT.md) used independent contexts at two viewport widths. A deliberately failed request cleared the displayed advice. Retrying after reload preserved one final receipt per viewport. Direct database readback distinguished a scored infeasible submission (zero) from an unsubmitted timeout (no score).

@@ ## Chapter 6 Conclusion
### 5.14 What the archive and the reviewer workflow validate

A rainfall archive can support an aligned comparison without establishing what was available to a responder. The Ahero contrast reverses when the reference changes; neither reference can authenticate local gauge rainfall or bridge passability. Likewise, the FEMA audit distinguishes amended authority, performer obligations, and reimbursements without recovering a certified declaration total. Keep the catastrophic funding test closed to substitutes even when several official sources agree on a rounded amount.

The observed browser, receipt, and rollback behavior applies to the scripted fixture on a local machine. It does not establish browser or proxy cache behavior in a deployment, trusted production enrollment or clock handling, independent AI advice effectiveness, or any human effect. Keep no-score timeouts separate from infeasible zero scores in a future study, preserve assignment and decision clocks in the audit trail, and obtain approval before enrolling participants.

@@ ### 6.2 Defensible use and next validation
The new RQ2 comparison strengthens the case for reporting reference dependence and abstaining when original availability is unresolved. The RQ1 and RQ3 accounting audit admits no additional target; the RQ5 browser and receipt tests advance reproducibility and do not replace the proposed human comparison.

@@ Coxon, G.,
Climate Hazards Center. (n.d.). *CHIRPS-GEFS* and *More about Early Estimates*. University of California, Santa Barbara. https://chc.ucsb.edu/data/chirps-gefs and https://chc.ucsb.edu/monitoring/early-estimates/info

@@ Geurts, P.,
GEOGLAM. (2026, April 2). *Crop Monitor for Early Warning, No. 114*. https://www.cropmonitor.org/crop-monitor-for-early-warning-202604

@@ Vaccaro, M.,
U.S. Government Accountability Office. (2006). *Disaster relief: Governmentwide framework needed to collect and consolidate information to report on billions in federal funding for the 2005 Gulf Coast hurricanes* (GAO-06-834). https://www.gao.gov/assets/gao-06-834.pdf

@@ ## Appendix B Allocation frontier
The separate archive-reference, accounting-vintage and durable-review checks linked in Sections 3.21 and 4.21 have their own provenance and replay records. They do not extend the four previously executed Appendix S/T/U/V notebooks or retrain the funding models. In the browser proof, the local harness stands in for a server; the static view is not a deployed application.
