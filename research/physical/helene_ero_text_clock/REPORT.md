# Helene: the original bulletin and the decoded GIS derive different clocks

**The 19:30 UTC panel label is corroborated by the raw bulletin.** The [Sep 25 issuing-center index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?day=25&month=09&source=KWNH&year=2024) links the exact Day 2 and Day 3 KWNH products at 19:30. In both, the WMO header and the message's EDT issue time agree on 19:30 UTC. The separate IEM GIS archive still gives 19:31 in `PRODISS` for both horizons. The 08:24 pair agree across all three clocks. Preserve the one-minute difference; there is no evidence to rewrite the decoded rows, equate GIS geometry with the raw text, or identify the reason for the offset.

| Sep 25 cycle | Day | Raw WMO and body issue (UTC) | Decoded GIS issuance (UTC) | Valid window (UTC) |
| --- | ---: | --- | --- | --- |
| Morning | 2 | [08:24](https://mesonet.agron.iastate.edu/api/1/nwstext/202409250824-KWNH-MENU98-RBG98E) | 08:24 | Sep 26 12:00–Sep 27 12:00 |
| Morning | 3 | [08:24](https://mesonet.agron.iastate.edu/api/1/nwstext/202409250824-KWNH-MENU98-RBG99E) | 08:24 | Sep 27 12:00–Sep 28 12:00 |
| Evening | 2 | [19:30](https://mesonet.agron.iastate.edu/api/1/nwstext/202409251930-KWNH-MENU98-RBG98E) | 19:31 | Sep 26 12:00–Sep 27 12:00 |
| Evening | 3 | [19:30](https://mesonet.agron.iastate.edu/api/1/nwstext/202409251930-KWNH-MENU98-RBG99E) | 19:31 | Sep 27 12:00–Sep 28 12:00 |

The [NHC figure](https://www.nhc.noaa.gov/data/tcr/AL092024_Helene.pdf#page=102) states 19:30 for Day 2. Its agreement with the raw clock does not change the prior 8/9 **exact GIS clock** match. A lookup under a 19:31 Day 2 raw-product ID returned 404; this is not proof that no 19:31 artifact exists anywhere. At a hypothetical 19:30 cutoff, the bulletin passes an issue-time-only screen, while the 19:31 GIS timestamp fails. Neither archive proves that the relevant item was actually public or received by a specified decision-maker at that cutoff.

## Reproduce the audit

Download the four exact products linked above, each named by its product ID plus `.txt`. Use the [pinned earlier GIS attributes](https://github.com/leonmarienga/ML-thesis/blob/e8a4c20980b83125309709c2f01d39938fdd2168/research/physical/helene_ero_clock/ATTRIBUTES.csv) as the second input: `python3 -I -B verify.py /path/to/texts /path/to/ATTRIBUTES.csv`. The [crosswalk](CROSSWALK.json) preserves all four object hashes and the matched validity keys. Two runs were byte-identical; a separate Node reading checked raw header lines, offsets and the one-day windows. Comparison was defined by date, horizon, morning/evening cycle, and exact validity keys, not nearest timestamps. This is a clock provenance example in one storm, not a spatial match, publication/receipt log, or hazard model validation. No funding or FY2025 outcomes read.
