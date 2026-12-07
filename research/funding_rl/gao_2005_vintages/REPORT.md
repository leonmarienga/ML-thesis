# Katrina accounting vintages: distinguish assignment authority, posted action and payment

**Audited 7 December 2026. Twenty-three published quantities verified; zero declaration-level signed outcomes admitted.** [GAO-06-834](https://www.gao.gov/assets/gao-06-834.pdf), printed pp. 13–16 (PDF pp. 17–20), directly contrasts FEMA's assignment-level reporting and performing agencies' own financial records. It supplies unusually informative falsification examples for label substitution, not a new cohort. The Katrina cases, including comparisons mixed with Rita, are not independent agency-level disaster replicates. This screen does not reopen examined held-year comparisons or score any model.

## What the dated examples show

| Candidate shortcut | Evidence against treating it as the target |
| --- | --- |
| Use one early FEMA assignment snapshot as a settled obligation. | Across reports/amendment descriptions, the Katrina DOD amount moved from about $2.2B on September 28, 2005 to $1.7B on November 3 and $1.1B on March 15, 2006. The Corps of Engineers amount instead rose from about $3.3B to $3.7B on October 20 and $4.0B on April 5, 2006. They are rounded snapshots at mixed reporting/amendment timestamps. No signed dollar deltas, posting dates, declaration scope or complete history can be inferred by subtracting the snapshots. |
| Treat the performing agency's own recorded obligation as FEMA's obligation. | DOD's April 5 report total of $638M included $157M for FEMA-requested work not formally ordered by assignment, leaving the reported $481M performer-side obligation for the scoped comparison (footnote 15). The same number **$481M** denotes the *broader DOD reimbursement total* elsewhere on the same date; there, removing $157M leaves $324M for the reimbursement comparison (footnote 16). Neither matching numerals nor the same as-of date make those distinct measures joinable. |
| Replace absent counterparty records with zero. | HHS had not recorded $90M FEMA reported by January 18, 2006 as of February 24; GAO says discrepancies were later reconciled. EPA lacked recorded obligations for $11.5M as of March; part was not communicated to the agency. Separately, FEMA showed no **approved expenditures** for Forest Service work as of March 29, but the Service reported about $170M expended as of January 31. No payment reported is not zero obligations, zero costs, zero need, or zero delivery. |
| Map a fiscal rule to the label observation window. | GAO describes a final **billing** expectation 90 days after assignment completion or termination. That does not certify a signed-action history, and it is not interchangeable with the research requirement of 36 calendar months after declaration plus a 90-day reporting allowance. The compilation date of the GAO report is not the date any ledger became available at decision time. |

## Admission contract and next step

Retain reporting/as-of date, signed action/event date, actual posting/revision time and public availability as separate clocks. Start with authenticated declaration, assignment and action identifiers plus signed amounts, amendments, deobligations and reversals. Preserve original event/transaction timestamp and a verifiable coverage certificate for the complete target window: declaration geography, assignment types, all providers, scope exclusions, the maturity lag, unresolved postings, reconciled sums, and certified zero only if the full roster is covered. A compatible declaration reappearing in a new report still belongs to its original episode. A rounded assignment snapshot or settled bill alone is not enough. Count zero new eligible episodes, not zero obligations.

The prior [GAO study-702026 search](../agency_appendix_discovery/REPORT.md) targeted earlier Defense support documents and headquarters unliquidated balances. This report closes a different public route, Katrina performer/FEMA accounting snapshots. Reopen only on an action-level public record or authorized access to a complete archive; do not request records without approval or delay the supervisor-review package. This was a read-only source check and did not touch frozen Track A or any of the 143 reserved FY2025 outcomes.

## Replay

The exact official GAO PDF is 739,239 bytes, SHA-256 `1648d863f00dd7553f45461e764cb83f8d2a3f2f343927ab6fa52538311aad01`. No PDF is copied into Git. `SCREEN.tsv` preserves types, known vintage precision and page anchors; amounts typed in USD millions inherit the audit's rounding. Run:

```sh
python -B -I -S verify.py /path/to/gao-06-834.pdf | cmp - CHECK.json
```

Clean replay matched. A one-field mutation of the Forest Service reimbursement zero was rejected. The verifier checks this curated evidence and the two separate DOD decompositions, not completeness or authenticity of unattained posting records.
