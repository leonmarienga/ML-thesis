# GAO 2016: a FEMA financial control total, not declaration-level labels

**Authentic funding-source check, 10 December 2026.** The [GAO-16-797 report](https://www.gao.gov/products/gao-16-797) establishes a useful pre-FY2025 aggregate accounting cross-check. It supplies no new independently comparable declaration outcome. We did not fit a model or open a reserved record.

## Reconciliation

Two official editions agreed on all 617 printed numeric cells extracted from selected rows of Tables 2, 5, 10 and 25. These editions are two renderings of the same source, not independent financial ledgers. Table 10's 38 rows and Table 25's ten rows reconcile with their own entity and period totals exactly at the published thousand-dollar precision. The audits also matched 65 repeated cross-table cells: 19 entity and overall obligation totals from Table 2, 22 fiscal-column/overall cells from the Table 5 Mission Assignment rows, and 24 Defense cells from Table 25. Table 25's source note identifies FEMA data: the matching Defense numbers are not separate confirmation from a performing-agency ledger.

| In-scope quantity | Published aggregate |
| --- | ---: |
| Total DRF Mission Assignment obligations, FY2005–14 study scope | $7,296.960M |
| Expenditures in that scope | $7,280.263M |
| Difference at published precision | $16.697M |
| Non-declaration activity | $117.409M obligations; $117.372M expenditures |
| Defense subtotal, already included in overall totals | $5,210.028M obligations; $5,206.658M expenditures |

The ten fiscal columns exclude the separately reported non-declaration column in Table 10. Using only those columns reconstructs $7,179.551M and $7,162.891M, not the printed totals. Seven of ten fiscal columns have equal obligations and expenditures at the table's precision; the aggregate gap is concentrated in 2013 ($15.788M). Equal annual aggregates are not a one-to-one match of signed and spent amounts. A printed zero is a zero for that displayed aggregate, not a certified zero for any declaration. Do not add Table 25 to Table 10.

## Admission and next evidence

Use the totals only as an external aggregate reconciliation check if a future extract has the same FEMA-side DRF scope, fiscal grouping and study treatment of non-declaration entries. Do not treat fiscal columns as action timestamps or use these totals to backfill individual declarations, determine a six-band label, or bound a retrospective net signed endpoint without matched scope and maturity. A future source must provide actual declaration and assignment keys, signed postings and revisions, and a comparable as-of vintage. The underlying GAO data-collection records are a retrieval lead, not verified accessible. No contact or data request was sent.

## Reproduction

Obtain the [original PDF](https://www.gao.gov/assets/gao-16-797.pdf) and [accessible PDF](https://www.gao.gov/assets/690/680038.pdf) as `original.pdf` and `accessible.pdf`. The parser checks exact PDF hashes before extraction. PDF page references (one-based): Table 2, page 25; Table 5, page 32; Table 10, pages 39–40; Table 25, page 79 original and 81 accessible. Page 31 describes the GAO collection source. Published totals and row-level derived numeric values, not the PDFs, are preserved here.

```sh
python -I -B reconstruct.py /path/to/pdfs /path/to/new-output
node verify.cjs /path/to/new-output
cmp published_kusd.csv /path/to/new-output/published_kusd.csv
cmp reconciliation.json /path/to/new-output/reconciliation.json
```

Tested with Poppler 25.03.0; two independent output directories matched byte for byte. A deliberately corrupted PDF was rejected before writing a result. The JavaScript verifier independently checked the arithmetic, duplicate subtotal and zero-label admission state. These are checks of the published aggregate and extraction, not proof of the underlying postings.
