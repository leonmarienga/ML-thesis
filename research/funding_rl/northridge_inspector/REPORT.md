# Early FEMA accounting audit: exact locator, ambiguous state-share rows

**New archival lead, no target admitted.** The earlier [Northridge/Missouri screen](../early_assignment_documents/REPORT.md) identified 187 pre-FY1994 open assignments with a pooled $143 million set aside, without a declaration-level ledger. [House Report 104-861](https://www.govinfo.gov/content/pkg/CRPT-104hrpt861/html/CRPT-104hrpt861.htm), printed pp. 92 and 95, now provides the exact underlying audit number and page references: FEMA Office of Inspector General **H-16-95, July 1995**, p. **69** for state-share estimates and p. **71** for the pooled closeout finding. That is a useful document retrieval target, not proof those pages contain signed entries. The public [August 4 Senate record](https://www.govinfo.gov/content/pkg/CREC-1995-08-04/pdf/CREC-1995-08-04-pt1-PgS11446-3.pdf#page=2) reproduces part of the OIG summary and confirms the general state-share and billing concerns, not the two page-level crosswalks or underlying ledgers.

| Reported item | What the source supports | Target treatment |
|---|---|---|
| Houston flood $254,000 | Estimated state share of assignments; federal headquarters did not know whether the sum had been collected | Not a signed federal posting. TX-1041 is a discovery lead, not an authenticated crosswalk. |
| Georgia flood $2–8 million | Estimated state-share range; same collection uncertainty; no declaration ID or date in paragraph | Two identifiable candidates, not one guessed label. No gross up or midpoint. |
| 187 pre-FY1994 open assignments / $143 million | Pooled reserves for bills still to be closed; no assignment/declaration roster in this summary | Cannot disaggregate or assume a certified zero for missing documents. |
| Northridge $103 million | Small Public Assistance projects in the next part of the House report | Different funding program: do not use as Mission Assignment obligations. |

[FEMA's July 1994 Federal Register amendment](https://www.govinfo.gov/content/pkg/FR-1994-07-27/html/94-18272.htm) identifies GA-1033, dated July 7, 1994. Its [October declaration](https://www.govinfo.gov/content/pkg/FR-1994-10-26/html/94-26548.htm) separately establishes GA-1042, dated October 19, for a new weather episode. The [February 1995 flood-insurance rule](https://www.govinfo.gov/content/pkg/FR-1995-02-07/pdf/95-2960.pdf#page=1) explicitly lists both TX-1041 (October 18, 1994) and GA-1042. Those prove identifiers and dates only. The short names used in the audit summary are insufficient to link a dollar amount to a declaration. This is a typed source-discovery roster and not an assertion that these are the only leads or independent evaluation cases.

[FEMA's indexed bibliography](https://www.fema.gov/sites/default/files/2020-07/fema_nfip_eval_bibliography.pdf#page=88) gives a legacy audit URL. Its current direct path and the bibliography PDF both returned HTTP 403 during bounded shell retrieval. The full audit and pages 69/71 were not recovered. A candidate Army archive endpoint also returned 403; no unofficial figure is admitted. The five accessible federal captures were verified locally and pinned; these URLs may return different wrappers later, so the checker rejects changed bytes. No archival order, outreach, payment or request was made.

**Next gate:** retrieve official page-level evidence for the audit if independently available; require declaration-linked signed postings, amendments and deobligations, reconciliation against complete accounting coverage, and chronological inputs before any candidate can enter external validation. State share, grant subtype, pooled reserves, humanitarian need and physical damage remain distinct. No Track A change or FY2025 outcome access.

```bash
sha256sum -c SHA256SUMS
python -B -I -S audit.py PATH_TO_EXACT_CAPTURES | cmp - CHECK.json
```

Requires Python and Poppler; restore the five pinned public files listed in `CAPTURED.tsv` and check `UPSTREAM_SHA256SUMS`. The full source bytes are not republished in the research branch. The manual crosswalk was separately checked against the House printed endnotes and Federal Register text.
