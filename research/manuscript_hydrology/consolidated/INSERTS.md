<!-- TABLES -->
- **T22.** Expected route decision loss under a one-check budget

<!-- METHODS -->
### 3.9 Observation-clock and limited-confirmation checks

To investigate whether a historical discharge baseline could be reconstructed at a forecast cutoff, we inspected two NCEI raw Hydrometeorological Automated Data System (HADS) data objects and their associated metadata for the already examined February 2024 Saint Helena episode. We kept the observation time, WMO heading, and storage metadata separate. The nomenclature and source metadata were checked before interpreting a quantity. A bulletin value does not prove the time at which a user could retrieve it.

A distinct synthetic decision experiment examined where to spend one available check when simultaneous routing opportunities have uncertain access. Its locked design used 20 equally weighted triples from six fictitious notice profiles, a false-dispatch loss three times the loss of a missed eligible slot, nominal check sensitivity and specificity 0.90, and no separate check cost. Any dispatch decision required modeled access probability above 0.75. We compared no check, a uniform random check, a check of the oldest notice, and a check chosen by the greatest marginal reduction in nominal expected decision loss. Separate evaluation regimes retained the policy decisions but weakened the check or made the assumed access priors overconfident. An independent calculation enumerated the eight joint access states in each round. The exercise intentionally omits actual field frequencies, delays, route correlations and dispatch outcomes.

<!-- RESULTS -->
### 4.9 Observation clocks and when checking fails to help

NCEI's paired daily objects retained 192 quarter-hour stage observations for February 3–4. Every stage heading lagged its observation by two to four minutes. The latest observation passing the February 4 12:00 UTC cutoff by heading was at 11:45 under an 11:48 heading, but no recipient's access was authenticated. The messages contain no same-site discharge and therefore do not support a vintage-matched discharge baseline at that cutoff.

In the synthetic study, targeting the check was best under the nominal assumptions and remained best in the specified prior-shift regime. With degraded check quality, each check policy lost to no check. The targeted check missed fewer eligible slots than no check in that regime (0.5832 versus 0.9400 per round) but falsely dispatched more often (0.1548 versus 0.0250). The reversal depends on the modeled relative cost. The independently enumerated result agreed exactly for all 240 method-by-round rows.

**Table T22.** Expected loss per three-route round under four fixed policies. Check quality and access priors vary only at evaluation time.

| Evaluation regime | No check | Random check | Oldest notice | Targeted check |
| --- | ---: | ---: | ---: | ---: |
| Matched assumptions | 1.0150 | 0.8343 | 0.9766 | 0.6086 |
| Degraded check quality (0.65) | 1.0150 | 1.1202 | 1.0856 | 1.0476 |
| Overconfident notice priors | 0.9000 | 0.7393 | 0.8976 | 0.6436 |

<!-- DISCUSSION -->
The HADS audit makes the timing problem more specific: a station message can support event-time and heading-time reconstruction without supplying the forecast target quantity or consumer receipt. A stage-to-discharge conversion would require a rating curve of known vintage and matching datum. The synthetic check experiment illustrates a different limitation: when a signal is less reliable than the controller assumes, it may encourage decisions that perform worse than making no check at all. This favors reporting misses and false decisions separately and examining how observation quality enters a policy. It does not establish an operational threshold or show that a route should be used or avoided.

<!-- CONCLUSION -->
Preserving an archive heading did not resolve discharge availability at the decision cutoff. In a separate synthetic route experiment, extra information helped only under some assumptions about its reliability and cost. These results reinforce the need to measure data availability and quality before making stronger claims about decision support.

<!-- TRACE -->
- [NOAA HADS observation-clock audit and bounded extracts](https://github.com/leonmarienga/ML-thesis/blob/dee64440aa9bb4e3b4b6b2fa32bce43b32486294/research/streamflow_vintage/hads_clock/REPORT.md); [NOAA archive metadata](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01673); [NWS WMO heading meaning](https://www.weather.gov/tg/headef).
- [Locked synthetic route-confirmation protocol](https://github.com/leonmarienga/ML-thesis/blob/3b1e104c2617ed241391c3e164c730493828df55/research/route_confirmation_budget/PROTOCOL.md); [route-confirmation results, code and exact ledger](https://github.com/leonmarienga/ML-thesis/blob/a7795f9bc1db4950433715a5841948aed2d8715b/research/route_confirmation_budget/REPORT.md).
- [Executed archive reproduction notebook](https://github.com/leonmarienga/ML-thesis/tree/1348f09b1a9e455f7102000da09e89873558e4d2/research/manuscript_hydrology/expanded_notebook) verifies selected funding, Saint Helena discharge, and fictional road-notice evidence on 61 pinned files. It does not replay the later HADS or limited-confirmation checks or retrain models.
