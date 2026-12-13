# Hurricane Harvey: a financial vintage is not a signed Mission Assignment history

**Disposition: no comparable monetary label or bound admitted.** FEMA's public fiscal reports can reconcile an event total at their published precision and show that prior-year totals change across report vintages. They do not supply the mission-level and declaration-level intersection needed to reconstruct signed net obligations at a common maturity.

## Episode and cutoff

[NOAA's cyclone report](https://www.nhc.noaa.gov/data/tcr/AL092017_Harvey.pdf) identifies one physical episode, AL092017. Preserve separate accounting identities for the [Texas major disaster DR-4332, August 25, 2017](https://www.govinfo.gov/content/pkg/FR-2017-09-11/pdf/2017-19196.pdf), the [Louisiana emergency EM-3382, August 28](https://www.govinfo.gov/content/pkg/FR-2017-09-12/pdf/2017-19262.pdf), and the [Louisiana major disaster DR-4345, October 16](https://www.fema.gov/sites/default/files/2020-03/FEMA4345DRLA.pdf). The August Louisiana declaration cited by EPA is the emergency date, not the later major disaster date. This is a source-backed grouping of these three records, not an exhaustive census of accounting aliases or evidence of an independent fit/test split. September 30, 2018 is a source reporting cutoff, 401, 398 and 349 calendar days after the respective declarations. It cannot stand in for the same declaration-relative maturity.

## Which account does the figure describe?

| Source and locator | Reported Harvey amount | Quantity and disposition |
| --- | ---: | --- |
| [FEMA DRF as of September 30, 2018](https://www.dhs.gov/sites/default/files/publications/FEMA%20-%20Disaster%20Relief%20Fund%20-%20September%202018.pdf#page=13), printed pp.10–11, Appendices B and C | $5,895M all DRF; $240M Operations | Appendix B shows $2,758M prior plus $3,126M FY2018 for Texas DR-4332 and $11M FY2018 for Louisiana DR-4345. These reconcile to the Appendix C event total. Appendix C gives event-level program figures, not declaration-specific Operations or MA records. The Q4 Operations entry is −$7M, not an individual deobligation. The absence of a separate EM row from these two listed major-disaster rows does not establish zero or allow reallocation. |
| [FEMA DRF as of November 30, 2018](https://www.fema.gov/sites/default/files/2020-08/fema_disaster-relief-fund-report_12-2018.pdf#page=14), printed pp.11–12, Appendices B and C | $5,853M prior FY2018 all DRF; $235M prior FY2018 Operations | Appendix B reports prior-year $5,843M Texas and $10M Louisiana, adjusted for current-year recoveries against prior obligations, rather than as-written September values. The revised figures reconcile again across appendices. Do not assign the entire revision to an individual mission or infer exactly when any component changed. |
| [GAO-18-472, Figure 16, printed p.78](https://www.gao.gov/assets/gao-18-472.pdf#page=86) | $264M labeled Mission Assignment | Combines actual obligations through April 30 and projections through September 30, 2018 and includes Urban Search and Rescue. It is a published program estimate, not a declaration-level realized ledger. Do not subtract the FEMA Operations figure and interpret the difference as a funding adjustment, and do not treat either as a lower or upper bound. |
| [EPA OIG 20-P-0010, Table 3, printed p.4](https://www.epa.gov/sites/default/files/2019-10/documents/_epaoig_20191023-20-p-0010.pdf#page=9), also [EPA's text edition](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100XXNF.txt) | $11,034,577.96 expended and reported reimbursed | Arithmetic reconciles all five entries. This audit covers one recipient agency's response spending; the report does not publish the underlying keyed signed forms, net balance by declaration, or a fixed-horizon posting ledger. |
| [EDA mission listing, Texas DR-4332](https://www.eda.gov/strategic-initiatives/disaster-recovery/ersf-mission-assignments) | No posted dollar figure for the entry | Confirms a Texas economic recovery assignment window (August 2017–March 2019). A service window is not a posting date, recipient receipt time, or signed balance. |

Program labels alone do not establish equivalence. For example, the [June 2018 DRF report's bridge table](https://www.fema.gov/sites/default/files/2020-07/disaster-relief-fund-report_6-2018.pdf) distinguishes other incidents' Direct Federal Assistance assignments in Operations from administrative assignments in Administration. It does not give a Harvey-specific crosswalk. The audited changes in Harvey are at printed $1M resolution, not precise transaction differences. The selected records support accounting context and episode grouping only, not economic damage, humanitarian demand or relief effectiveness.

## Verification and admission gate

`DECLARATIONS.tsv` preserves the identity evidence. `SOURCES.tsv` is a bounded manual transcription with two explicitly derived September all-program subtotals, not a raw export. Cross-checked the EPA PDF against its EPA text edition and FEMA appendices against one another. Leave source reporting cutoffs distinct from publication/receipt; no first release date was assigned. Reproduce the arithmetic and calendar checks with:

```sh
sha256sum -c SHA256SUMS
python -I -B -S verify.py | cmp CHECK.txt -
```

The checker refused a one-dollar change to the reported EPA total. It is an arithmetic and input-scope check, not an authenticity test of an unpublished ledger.

Before scoring, require declaration, agency and mission identifiers, versioned signed base and amendment actions (including decreases and replacements), independently proven roster coverage, and a comparable declaration-relative cutoff. Determine episode exposure before claiming independence. This case adds no label, no prediction, no allocation inference and no candidate promotion. No FY2025 outcomes or frozen Track A were used or changed.
