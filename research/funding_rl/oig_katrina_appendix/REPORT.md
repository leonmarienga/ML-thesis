# Katrina audit: 97 task descriptions are not a financial ledger

**Pre-FY2025 source-audit result, not new FEMA funding labels.** The March 2006 [DHS Inspector General report OIG-06-32](https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf#page=84) contributes a Katrina-era inventory that is different from the [earlier GAO agency-level monetary snapshots](../gao_2005_vintages/REPORT.md). It documents task metadata while identifying why that metadata cannot reconstruct signed obligations.

## What the two parts measure

Report pages 76–77 give 438 qualifying assignments across the three affected states: 341 in support of federal operations and 97 at state request. The audit's Appendix L, printed pages 174–177, lists those 97 state-request entries by a table-local number, tasked agency, MA type, a calendar date, and free-text task description. The count for every state matches the narrower category on page 77. DFA is direct federal assistance; TA is technical assistance. These are task categories, not two measures of expenditure or distinct phases of one financial action.

| State | Total in body | Federal operation in body | At state request | Appendix DFA / TA |
| --- | ---: | ---: | ---: | ---: |
| Louisiana | 156 | 109 | 47 | 43 / 4 |
| Mississippi | 237 | 193 | 44 | 37 / 7 |
| Alabama | 45 | 39 | 6 | 5 / 1 |
| **Total** | **438** | **341** | **97** | **85 / 12** |

The broader table omits denied, cancelled and incompletely processed entries, fully deobligated assignments in the review period, and actions altering funding, duration or scope (note 69). The audit did not examine the federal-operation category in depth (note 70). Note 66 describes activity being reissued under an approved declaration when accounting moves from the surge code to the declaration code. It is therefore unsafe to date-deduplicate all activity, or to combine early-and-later counts as if they were a complete lifecycle. As one scope example, the report discusses Alabama activity on August 30 while its state-request window starts September 1. The two dates are not evidence of a reporting delay or erroneous task dates.

## What can and cannot be linked

The Appendix L numbering starts again by state and type, so the printed row number is not a government finance ID. The combination of state, date, type and agency is also insufficient: **97 entries give only 78 distinct combinations**. Thirteen combinations cover 32 rows, and collapsing each to one would discard 19 rows. Four Louisiana direct-assistance entries for the same agency on August 30 provide the largest collision. These rows correspond to different descriptive tasks in the audit; no financial identity is inferred. Three state tables remain **one disaster episode**.

The Appendix L rows do not supply authoritative declaration and assignment IDs, signed transactions, posting clocks or amendments and deobligations. Neither amount zero, a bound, an agency-total allocation, nor retrospective day-of-issue eligibility follows. The date is preserved as printed only, not a verified signature timestamp or public receipt clock. Request, assignment, expenditure, delivery and need remain separate. No row was joined into a model or scored.

## Verification and reuse

- Used indexed text from the [OIG copy](https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf#page=84) and separately parsed the [mirror's rendering of the same audit](https://www.disastersrus.org/katrina/OIG_06-32_Mar06.pdf#page=1). Their 97 factual projections agree in all six shared fields (state, ordinal, type, date, agency, printed page); the two index line anchors differ. These are not independent auditors or disasters. The shell could not obtain exact PDF bytes (403 from government links and 503 from mirror); indexed page metadata and tabular facts were verified, not document hashes. No task descriptions or full document are republished.
- [OIG projection](OIG_INDEX.csv), [mirror projection](MIRROR_INDEX.csv), [scope and source keys](scope.json) and [machine verification](CHECK.json). Run `sha256sum -c SHA256SUMS` and `python -I -S verify.py | cmp - CHECK.json`. The verifier rechecks matching scope, document-local ordering, source anchors, within-type ordinals, body percentages and ambiguous keys. A date mutation in one projection is rejected.
- Any future institutional intake requires a declaration-to-assignment crosswalk plus a complete, reconciled history of signed posting changes, retained by transaction and accounting vintage. Appendix R, printed pages 185–186, confirms examination of a sample of assistance requests and work orders, a locator only. Public document leads did not yield that transaction history. No external requests, costs, new claims of funding performance, FY2025 access, frozen Track A changes or edits to the sealed supervisor-review package.
