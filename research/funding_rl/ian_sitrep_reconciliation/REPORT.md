# Hurricane Ian: dated Mission Assignment snapshot versus financial balance

**Disposition:** authentic declaration-specific summary, usable to demonstrate accounting granularity, not an authenticated early feature or final signed target. This extends the [Ian staging-clock audit](../ian_staging_clocks/REPORT.md) without converting public logistics evidence into a mission count.

## Source and scope

The [FEMA situation report #22 cover](https://content.govdelivery.com/attachments/USDHSFEMA/2023/02/16/file_attachments/2412461/DR4673_SitRep_22%2002162023.pdf#page=1) lists DR-4673-FL, DR-4675-STOF, and DR-4680-FL. The header over the [specific table on printed page 28](https://content.govdelivery.com/attachments/USDHSFEMA/2023/02/16/file_attachments/2412461/DR4673_SitRep_22%2002162023.pdf#page=28) restricts the Mission Assignment observations to Ian DR-4673-FL. The unrelated Nicole staffing table on the same page is not part of the Ian count. Page-rendered values matched the parsed table. The [initial Federal Register declaration](https://www.govinfo.gov/content/pkg/FR-2022-10-25/html/2022-23146.htm) identifies September 29, 2022 as the declaration date; the Register notice was published October 25. In the February 16, 2023 report, the 07:00 ET operational-period end, 09:18 ET assignment summary, 09:32 ET finance snapshot and 14:00 ET compilation are distinct. The assignment snapshot is 140 calendar days after declaration. The archive does not establish first public release or recipient receipt.

| Scope on page 28 | Count | Active | USD |
| --- | ---: | ---: | ---: |
| Federal operations support (FOS) | 133 | 15 | 125,163,830 |
| Direct federal assistance (DFA) | 25 | 2 | 195,849,463 |
| Reported assignment total | 158 | 17 | 321,013,293 |
| Finance: available obligations attributed to assignments | n/a | n/a | 154,918,571 |

The published DFA amount includes **$194,658,555 federal** and **$1,190,908 state**. Subtracting that explicit state share yields an arithmetic FOS-plus-reported-federal-DFA snapshot of **$319,822,385**, not an independently certified net federal obligation. The $166,094,722 difference between the assignment summary total and finance's available assignment line is also only arithmetic. The finance line adds to the other two available-obligation categories, and the posted commitments, expenditures and available funds reconcile to allocations in that separate table. The difference cannot be called de-obligations, disbursements, unmet need, a deficit or uncertainty bounds without underlying reconciled accounts. The 141 difference between reported count and active count is a snapshot status difference, not a verified closed-assignment roster. The [2024 FEMA policy definitions](https://www.fema.gov/sites/default/files/documents/fema_policy-104-010-3_mission-assignments_2024.pdf) give later use of FOS and DFA terminology; they are not evidence of Ian's transaction-level terms in 2022.

## Admission and replay

No linked initial form, identifiers sufficient to deduplicate amendments, complete signed obligations/de-obligations, or matched final maturity certificate is attached. The published amount and mission counts are therefore withheld from the fitting, inference, and validation features/targets. Ian's two declarations cannot be presumed independent episodes or assigned each other's amounts. No historical model rerun or promotion, no formal data request, and no access to the FY2025 reserved outcomes.

`python -IB verify.py | cmp - result.json` tests exact integer identities, chronology and seven negative substitutions. `node audit.cjs` checks three reported derived identities in rearranged form. The committed JSON is a narrow transcription from public pages, not the full source PDF or a provisional training label.
