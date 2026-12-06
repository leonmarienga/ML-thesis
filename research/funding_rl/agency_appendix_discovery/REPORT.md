# GAO 702026: early FEMA accounting records and event identity screen

**Result: a new archival search key and five verified declaration identities, but zero comparable funding outcomes.** This source audit asks whether provider-side disaster assistance and FEMA's headquarters accounting snapshot can be linked to the declaration-level signed Mission Assignment endpoint without substituting a different quantity. No model was fit.

## Evidence and scope

- [GAO-01-9](https://www.gao.gov/assets/gao-01-9.pdf), printed pp. 18–21, 36 and 47 (PDF pp. 20–23, 38 and 49), gives two concrete document families: formal support requests received by the Office of the Secretary of Defense and responses collected from military providers for GAO (study code **702026**). The military data were incomplete. GAO excludes the Army Corps of Engineers and limits National Guard coverage to presidentially required federal support. Search [NARA RG 330](https://www.archives.gov/research/guide-fed-records/groups/330.html) and [RG 411](https://www.archives.gov/research/guide-fed-records/groups/411.html) as broad finding aids, not confirmed series or proof of workpaper retention.
- The scanned FEMA letter, **January 5, 2001**, office **RR-RC-AD**, reports **33 open headquarters assignments and $30,679,607 unliquidated** in the context of delayed Defense billing and incomplete documentation. The letter date is not a posting vintage. Neither span of declarations nor the assignment roster, sums of signed actions, regional universe, closure status outside headquarters or reconciliation is shown. No per-declaration amount or certified zero can be recovered from the pool.
- GAO Appendix III pools **319 support instances** for six named storms, including Floyd, across domestic and overseas operations. These are neither 319 declarations nor 319 financial entries. The Oklahoma tornado example in Appendix I uses seven days times peak staffing of 11 to estimate **77 staffdays**, not a signed assignment or observed person-day ledger.
- The [September 20 White House fact sheet](https://clintonwhitehouse6.archives.gov/1999/09/1999-09-20-fact-sheet-on-efforts-in-response-to-hurricane-floyd.html) independently corroborates a multi-state assistance response, but explicitly includes both Army Corps activity and state-controlled National Guard, outside GAO's selected coverage. Do not sum or ratio the staffing estimates. Its reported commodities moved into a four-state affected area under USACE monitoring are neither recipient-level delivery nor demand. Its Commerce paragraph specifically attributes fishery loss to Dennis **and** Floyd: this is an example of cross-storm outcome dependence, not ground truth for either storm alone.
- [GAO-03-926, note 2](https://www.gao.gov/assets/a239485.html), separately cites **$1.08 billion in FEMA spending** for Floyd across 13 Eastern Seaboard states. This is not a declaration/action ledger, a payment-to-obligation crosswalk or a basis for dividing by states. Do not reconcile it arithmetically against the earlier 33-assignment balance.

## Identity and endpoint gates

The [Oklahoma amendment](https://www.govinfo.gov/content/pkg/FR-1999-05-21/html/99-12926.htm) confirms OK DR-1272, declaration date May 4. Its 100% cost-share rule is not a posted amount. The [North Carolina Register pages](https://www.govinfo.gov/content/pkg/FR-1999-10-12/pdf/99-26527.pdf) distinguish Floyd NC DR-1292 from NC EM-3146, despite near-identical policy wording, and explicitly name Dennis for PA DR-1298. The [Virginia declaration](https://www.govinfo.gov/content/pkg/FR-1999-09-28/pdf/99-25175.pdf#page=2) confirms Floyd VA DR-1293. All five identifiers are discovery metadata, not five independent cases: the three Floyd declarations belong to the same storm. Dennis and Floyd are listed separately as storms, not certified as independent accounting episodes.

No public result screened supplied declaration/assignment/action keys with signed amendments and deobligations, complete as-of coverage for the 36-calendar-month sum and another 90 days for reporting. A reporting lag does not create financial coverage. Retain both the official policy date and later publication date, and do not infer what a decision-maker received. An unverified or scope-incomplete row is unavailable, not zero. No training/test membership was changed. No Track A or FY2025 outcome access, archival request, outreach, or model promotion.

## Replay

`SCREEN.tsv` records typed quantities and discovery identities. The main GAO PDF was retrieved as exact bytes, 700,046 bytes, SHA-256 `b6332c15cffc96275fc3af58940ad7f3f2f6cd2aa5bc504476acabe84cfa7c14`. Appendix VI was checked through raster inspection and OCR. Other cited texts were checked at their official web locations; they are not local byte-verified captures. The GAO PDF is not duplicated on the branch.

```sh
python -B -I -S audit.py /path/to/gao-01-9.pdf | cmp - CHECK.json
```

This checks the pinned PDF, its study identifier, selected printed scope facts, the roster, and rejection of non-comparable evidence. It does not claim absence of any surviving archives. Close this public screen; reopen on a distinct primary record with action keys and eligible coverage. The supervisor-review package is not gated on finding those records.
