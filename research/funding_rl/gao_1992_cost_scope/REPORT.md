# RQ1/RQ3: 1992 disasters, estimated reimbursement is not signed obligation

The official [GAO NSIAD-93-180 release](https://www.gao.gov/products/nsiad-93-180), dated June 18, 1993, presents estimates from DOD and Corps cost records for four locations from three storm episodes. Its [Appendix V](https://www.gao.gov/assets/nsiad-93-180.pdf#page=31), printed pp. 29–31, is a useful pre-2010 discovery source. No independent *comparable outcome* was admitted. This report was public months after the 1992 disasters; it does not establish which underlying records were available to decision-makers, or when they received them.

## Reconciliation

| Location / episode | DOD table, USD million | Corps table, USD million | Arithmetic sum, USD million | Thesis band numbers if one incorrectly used DOD / Corps / sum |
| --- | ---: | ---: | ---: | ---: |
| Florida / Andrew | 99.894 | 412.290 | 512.184 | 4 / 5 / 6 |
| Louisiana / Andrew | 0.669 | 6.116 | 6.785 | 2 / 3 / 3 |
| Hawaii / Iniki | 11.313 | 22.731 | 34.044 | 3 / 3 / 3 |
| Guam / Omar | 5.755 | 0.126 | 5.881 | 3 / 2 / 3 |
| Total across all locations, not a declaration | 117.631 | 441.263 | 558.894 | 4 / 5 / 6 |

The rounded report headline (about $559M) agrees with the grand sum. The DOD table provides incremental costs, excluding ordinary fixed personnel costs, while the Corps described billing total covered costs. Appendix V's text immediately after V.2 is internally awkward in referring to V.2 for non-Corps figures, but the [letter's reimbursement description on pp. 8–9](https://www.gao.gov/assets/nsiad-93-180.pdf#page=10) explicitly contrasts the two scopes. Corps Guam category detail is unavailable (21 blank cells), **not** 21 observed zeros. The printed other-location Corps category totals sum to $441.137M; the separately printed Guam total of $0.126M explains the difference from $441.263M without allocating it among categories. Andrew's Florida and Louisiana locations are not independent episodes.

The last column is a rejected mapping, not a restatement of model performance. It shows why a generic phrase like “disaster costs” is insufficient: the same Florida location would cross both the $200M and $500M boundaries depending on what was extracted. Nor can these estimates be inflated, deflated or converted into a reliable signed net obligation using cost-sharing percentages. In particular, the [Guam amendment](https://www.govinfo.gov/content/pkg/FR-1992-09-28/pdf/FR-1992-09-28.pdf#page=95) distinguishes the 75%/95% Public Assistance tiers from its 100% Individual and Family Grant rule, and the [Hawaii amendment](https://www.govinfo.gov/content/pkg/FR-1992-10-13/pdf/FR-1992-10-13.pdf#page=119) specifies 100% for authorized Public Assistance costs *above* its per-capita threshold. Treat the GAO summary language about waivers as context, not a universal transaction multiplier. These cited notice pages are contextual checks; the complete Federal Register issue PDFs were not retrieved and are not part of the binary-pinned reconciliation.

## Evidence gate and replay

Still needed: a declaration-to-assignment crosswalk with unique IDs and matched original scope, signed obligation and deobligation entries or a certified equivalent with a stated as-of date, and evidence of completeness at a comparable maturity cutoff. These tables provide none of those gates; they are also not validated lower or upper bounds. They do not measure damage or humanitarian need. No records request, model fitting, promotion, historical test reuse, or FY2025 access. Frozen Track A and the sealed review package are unchanged.

The publisher PDF was fetched twice, byte-identically, 2,865,224 bytes and SHA-256 `64cd2c738853c2f8dffd7d19c4c8a126b2abc53a4ba7afe19fdb86bd70cba73b`. [Component transcription](COMPONENTS.csv) and [printed totals](TOTALS.csv) use nominal thousands of USD. All 39 category rows and both total rows also match a Poppler layout extraction of PDF pages 32–33 (one-based). A deliberately altered PDF was refused. Poppler reports a nonfatal PDF form metadata warning.

```sh
curl -fsSL https://www.gao.gov/assets/nsiad-93-180.pdf -o gao.pdf
python -I check_source.py gao.pdf
python -I verify.py | cmp RECONCILIATION.csv
```
