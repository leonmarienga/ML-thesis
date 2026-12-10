# Helene: can dated USACE mission counts support an early forecast update?

**Discovery result:** Three official Corps of Engineers infographics report 28, 34 and 34 open-plus-closed FEMA mission assignments for the Corps' Helene response. The published artifacts available through search identify three status dates but do not establish which edition an external analyst could actually see by a historical cutoff. No vintage is admitted to the forecasting dataset, and the dollar fields are not extracted.

| Printed status (timezone not stated) | Printed response day | Date in filename | Open | Closed | Date-only offset from the 28 Sep NC declaration |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 Oct 2024, 1200 | 19 | 11 Oct | 27 | 1 | 12 |
| 17 Oct 2024, 1200 | 25 | 17 Oct | 33 | 1 | 19 |
| 25 Oct 2024, 1200 | 33 | 25 Oct | 33 | 1 | 27 |

Exact publisher links are in [the edition manifest](EDITIONS.csv). The PDF text returned by the search service and index excerpts both exposed the count fields, but both reflect the same publisher; they are not independent operational observations. The first filename is one calendar day later than its printed status, and all three share an apparent October 5 template title. The response-day counters and declaration offsets are not interchangeable. The Corps' current public index at https://www.usace.army.mil/Helene/ returned HTTP 403 in the cloud browser; exact source bytes, publisher headers, pre-cutoff capture records, and recipient receipts were not verified. The publication date cannot be inferred from search indexing, a filename, a template date, an as-of banner, or a current server header.

The date anchor comes from [FEMA's North Carolina DR-4827 assessment](https://www.fema.gov/sites/default/files/documents/PDAReport_FEMA4827DRexpedited-NC.pdf#page=1), used only to illustrate calendar alignment. It does not identify the geographical scope of the Corps' totals. No individual or root lineage keys are exposed. A rise of six in stock is not proof of six specific new missions, and one closed record is not a count of delivered services. The [FEMA congressional statement](https://docs.house.gov/meetings/GO/GO00/20241119/117731/HHRG-118-GO00-Wstate-CriswellD-20241119.pdf#page=9) describes a combined Helene–Milton federal operation across agencies, not an extension of this series.

## Admission rule for a later update test

Predeclare a consumer (an external analyst), an exact declaration anchor, and day 1/7/30 decision cutoffs. Admit only source editions matched to the episode, declaration and consumer scope, with verifiable exact bytes and witnessed public availability by cutoff. An archive capture can bound availability by the capture time, not identify the first publication; prove actual receipt separately if that is the estimand. Freeze a stable root assignment ID and dated lifecycle/parent keys; do not count amendments, linked reissues or in-scope task orders as additional root missions. Missing or unconfirmed coverage is unknown, not zero.

[42 U.S.C. § 5189h(b)](https://uscode.house.gov/us/usc/119-118/t42/s5189h/) sets publication and update duties for covered large assignments/task orders, not evidence of their actual posting timestamps or complete assignment coverage. The dollar criterion for visibility can affect the count even when dollar predictors are entirely excluded. Track the observation mechanism separately. On the same episode-disjoint chronological test roster, compare a metadata-only forecast and a simple fixed-cutoff count/type update before considering sequential policies. Use comparable signed-action outcomes at a single declared maturity, never use later counts as earlier features, and report availability, coverage and predictive performance separately.

Run `python verify.py` for source-manifest consistency and the nominal date screen. By days 1/7/30 the printed calendar dates yield 0/0/3 editions from this limited set; the actual admission test yields 0/0/0. These are not counts of all assignments in those windows. No FY2025 dataset or target outcomes opened, no model fitted, and no change to frozen Track A.
