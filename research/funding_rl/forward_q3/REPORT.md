# FY2026 forward discovery roster, July–September

**Authentic declaration metadata only. The strict source-agreement gate failed. None of these declarations is admitted for monetary validation.** The locked cohort ends before October 1 and excludes FY2025 on the server. Only ten metadata fields were queried; no obligation or funding outcomes were requested.

## Source discrepancy

- [OpenFEMA](https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries) returned 231 projected area records representing **17 unique major disaster declarations** with dates from August 3 through September 1. This is the source response, not necessarily a complete universe of future eligible cases. Eleven recorded incident periods began before July 1. The earliest day after the maturity floor ranges from November 2 to December 1, 2029; the floor does not guarantee a mature, accessible ledger.
- The same date-window and fiscal-year filter on the [FEMA ArcGIS representation](https://services9.arcgis.com/GDVaV4SDJDDBT8gi/ArcGIS/rest/services/Disaster_Declarations_Summaries_v2/FeatureServer/0) returned HTTP 200 with zero features. It reported July 30 as Last-Modified, earlier than the first declaration in the OpenFEMA slice. This is consistent with an older returned edition, not proof of the dataset's release schedule, reason for incompleteness, or source independence.
- The exact-ID same-FY GIS query still returned the June Louisiana control DR-4927-LA but not the August Mississippi DR-4930-MS. The control still ends on June 18 in this response. The [September 29 Federal Register package](https://www.govinfo.gov/content/pkg/FR-2026-09-29/html/2026-19857.htm) separately verifies August 3 as the Mississippi declaration date and shows that Louisiana's second amendment (issued August 3) extended its earlier 17–18 June window through June 24. This does not tell us when the GIS edition or any June decision inputs became available to an operator.

## A cross-quarter purge

The [Q2 roster](https://github.com/leonmarienga/ML-thesis/blob/01cc0b5/research/funding_rl/forward_q2/PROVISIONAL_FRAME.tsv) and this slice share no declaration IDs but have three intersecting captured interval pairs, all involving the amended Louisiana window. Across the 17 new declarations there are 24 within-slice overlapping pairs. Intervals alone fail to distinguish a common storm, remnants, unrelated overlapping events, and administrative periods. The two FEMA notices name Arthur for both **DR-4927-LA and DR-4930-MS**; the [NHC post-analysis](https://www.nhc.noaa.gov/data/tcr/AL012026_Arthur.pdf) dates the tropical cyclone to June 17–18, not through either full FEMA incident period. Conservatively keep the two declarations in one purge group. Do not represent the two non-Arthur overlaps as matches, declare the other 16 rows independent, or substitute the NHC dates for FEMA's. This overlay does not rewrite Q2, certify a holdout, or justify promoting any model.

## Reproduction

The source responses are deterministic gzip; the exact-ID control is verbatim JSON. `CAPTURE_SHA256.txt` pins the raw bytes and `SOURCE_CLOCKS.tsv` records the clocks. The protocol, acquisition and diagnostic queries define the projection; no real-time publication or data-receipt claim follows from them. At fresh extraction with Python 3.12:
```sh
sha256sum -c SHA256SUMS
python -B -m unittest test_gate
python -B -I replay.py > strict.tsv 2> strict.stderr
# Expected nonzero, zero data bytes, and strict.stderr identical to STRICT.txt.
python -B -I replay.py --provisional | cmp - PROVISIONAL_FRAME.tsv
python -B -I verify.py | cmp - CHECK.json
```
The pinned Federal Register HTML is not mirrored; `python -B -I verify.py notices.html` independently validates the exact digest and three docket sections if supplied. The NHC source was verified through indexed official content after the direct PDF denied access; no archive bytes claimed. No training, independent outcomes, decision-time access, logical corroboration of all 17 declarations, frozen-track modification or fixed manuscript-release change.
