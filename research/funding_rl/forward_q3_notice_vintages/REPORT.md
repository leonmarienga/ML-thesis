# Original notices expose end-date leakage in two FY2026 discovery records

This audit checks four declarations from the prior [label-free Q3 roster](../forward_q3/REPORT.md). It is a bounded documentary comparison. It does not validate the GIS feed, prove original public receipt, establish a complete notice history, or admit a funding outcome.

| Declaration | Archived first notice | What the later or current edition says |
|---|---|---|
| DR-4933-IN | [Aug 31 issue](https://www.govinfo.gov/content/pkg/FR-2026-08-31/html/2026-17755.htm), notice issued Aug 25: incident began Aug 11; still continuing. | [Sep 14 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-14/html/2026-18747.htm), amendment issued Sep 9: end Aug 24; the [Sep 30 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-30/html/2026-19943.htm) repeats it. OpenFEMA's current date agrees with the amended edition, not with a value supplied in the initial notice. |
| DR-4935-TX | [Sep 9 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-09/html/2026-18354.htm), notice issued Sep 1: began July 12; continuing. | The checked [Sep 30 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-30/html/2026-19942.htm), amendment issued Sep 24, states Aug 4 as the close, matching the current OpenFEMA date. This is an authenticated later appearance, not a claim that no earlier amendment exists. |
| DR-4934-ND | [Sep 15 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-15/html/2026-18907.htm), notice issued Sep 1. | The first inspected notice already states June 7–9; no edit shown in the sampled documents. |
| DR-4944-CO | [Sep 11 issue](https://www.govinfo.gov/content/pkg/FR-2026-09-11/html/2026-18519.htm), notice issued Sep 1. | The first inspected notice already states June 27–July 29; no edit shown in the sampled documents. |

With only the verified archive issues dated strictly before each cutoff, 20 inspection cells yield six without a prior checked document, four with a continuing incident and ten with a documented close. These are selected case-time checks, not an estimated leakage rate. An end date may precede a declaration and yet not have been given when that declaration was issued. Do not backfill the current registry close for a continuing notice. Use explicit missingness or an edition-specific field. Retrospective use for conservative event grouping is different from admitting a feature to a decision-time model.

Seven exact notices passed agency, document, docket and date tests. Three promising-looking search links were rejected from exact HTML: a Housing and Urban Development action, an Indiana amendment linked by a Texas PDF page snippet, and a Securities and Exchange Commission notice. Neither the page snippet nor the neighboring page's date is sufficient evidence.

## Reproduction

The `SOURCES.tsv` index points to exact GPO documents. Raw copies were captured 4 Dec 2026 but are not mirrored here. Re-download into the working directory using `bash acquire.sh`; compare checksums with `sha256sum -c CAPTURE_SHA256.txt`. If the official bytes have changed, do not substitute silently. `PINNED_Q3.tsv` is an exact copy of the prior roster at Git blob `d1c95eee28fd492cf0f0bcd2921745af5416f2ad`, kept as a retrospective comparison only. Then:
```sh
python -B -I audit.py . --table | cmp - VINTAGES.tsv
python -B -I audit.py . | cmp - CLOCK_REPLAY.tsv
python -B -I verify.py
sha256sum -c SHA256SUMS
```
Independent SQLite checks the as-of comparison. It does not certify entire federal archive coverage or upstream publication timestamps. No changes to frozen Track A, FY2025 embargo, available monetary evidence or the fixed review release.
