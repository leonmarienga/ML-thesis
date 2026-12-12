# Maui wildfire: document-level mission assignment reconciliation (RQ1/RQ3)

**Result:** Six USDA Forest Service assignment chains under FEMA DR-4724-HI were reconstructed from 15 public copies of FEMA Form 104-FY-21-119. The documented action amounts sum to **$353,266** for these six published chains. This is an auditable subset of administrative actions, not a declaration-wide funding label, a final reimbursed total, a damage estimate, or humanitarian demand. The episode is already inside the 2010–2024 historical study period; the new document source does not create a new independent test population.

| Stable ID suffix | Originals / amendments | Initial amount | Latest cumulative on retrieved forms |
|---|---:|---:|---:|
| FS-01 | 1 / 2 | $75,000 | $108,000 |
| FS-02 | 1 / 3 | $25,000 | $107,210 |
| FS-03 | 1 / 0 | $81,856 | $81,856 |
| FS-04 | 1 / 4 | $8,000 | $8,000 |
| FS-05 | 1 / 0 | $47,200 | $47,200 |
| FS-06 | 1 / 0 | $1,000 | $1,000 |
| Retrieved subset | 6 / 9 | $238,056 | $353,266 |

### Two ways to get it wrong

1. **Treat each signed-looking form as a different mission or add all displayed cumulative amounts.** The ledger preserves stable MA number, unique IFMIS action ID, explicit preceding IFMIS ID, and amendment index separately. Within each chain the incremental amount column (amount for the action, in integer cents) telescopes to the last documented cumulative amount. Summing all repeated cumulatives instead produces $742,476, an overcount of $389,210. Four FS-04 amendments record no incremental amount. Its October 24 form changes the stated cost-share basis to 90/10 yet shows $0 in the action box and $8,000 cumulative; its January 22 form extends performance without new funding. Neither establishes payments or a final federal-state settlement. See the [FS-04 base](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-04.pdf), [cost-share amendment](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-04-02.pdf), and [no-cost extension](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-04-04.pdf).
2. **Promote a replacement, document status, or dated snapshot into financial closeout.** The [FS-02 original](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-02.pdf) explicitly replaces HI-23080902-USDA-FSA-02. That is a cross-assignment replacement link, unlike the within-FS-02 transaction chain. The predecessor's balance and reversal/transfer are not established, so the predecessor is neither added nor assumed to be zero. The absence of a PDF cryptographic signature is not evidence of a forged form, but the audit verifies the public copies, not their underlying signatures or IFMIS settlement. The office forms show printed approver entries and the footer status IFMIS Closed against action IDs; these are not independent final settlement evidence. Billing, expenses, payments, and later deobligations outside retrieved forms remain unknown.

### Separate event, action, snapshot and availability dates

The declaration date is [August 10, 2023](https://www.govinfo.gov/content/pkg/FR-2023-10-20/pdf/2023-23190.pdf), distinct from the incident start on August 8 and [incident closure on September 30](https://www.federalregister.gov/d/2023-26277). By the forms' **obligation date** (inclusive calendar day), the observed subset accrues as follows: day 0 $0; day 7 $75,000; day 21 $241,856; day 30 $297,056; day 35 $342,266; day 49 $353,266; day 120 $353,266. Day 0 zero means zero selected forms by that date, not zero actual activity or funding. Three form print dates are later than the obligation date entered in Section VII. The August 31 FS-01 supplement is a scanned derivative and has a separately dated handwritten state approval on September 1. The exact cost entry, local printed form clock, administrative as-of date, approval/processing steps, and receipt/publication are different fields. No original time-zone offset or original public/recipient receipt is established. In particular $56,210 of the subset is dated after day 30; using the last recoverable cumulative amount at day 30 would incorporate those later actions even before availability is considered. No action is newly admitted as a decision-time feature.

### Compare scopes without adding values

The [SAM.gov debris solicitation](https://sam.gov/opp/2ab14221ea284c7c9d64595e40a92391/view) names the USACE-specific debris assignment 4724DR-HI-COE-POD-09. A solicitation is a downstream procurement document, not Section VII for that assignment. In [USACE congressional testimony](https://www.govinfo.gov/content/pkg/CHRG-118hhrg56883/html/CHRG-118hhrg56883.htm) ten Corps assignments were described as just over $1.15B at that hearing, whereas [GAO's wildfire assistance audit](https://www.gao.gov/assets/880/876323.pdf#page=30) reported nearly $950M obligated for debris removal as of July 2024. These are different scopes and vintages, not amounts to add, and neither establishes a reconciled DR-4724 target. The $353,266 Forest Service subtotal would fall in the thesis's $100K–$1M band if misused as the disaster total. The Corps figures alone are larger than the $500M threshold, but are not the thesis label. **No band, model row, independent validation claim, or performance change was admitted.**

### Provenance, reproduction and limits

[ACTIONS.json](ACTIONS.json) links each exact provider URL and SHA-256. Only Section VII, its footer, and key categorical context were retained; no names, contact fields, signature images or full PDFs are committed. All 15 documents were retrieved from the Forest Service and Section VII was visually checked. Poppler extracted 14 source pages; the image-only [FS-01 supplement](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-01-01.pdf#page=2) was transcribed from the raster, with OCR cross-check of the delta/date and action chain. The list is a bounded filename screen, not an agency catalog. The 13 checked 404s in HTTP_STATUS.tsv cover only the exact URLs under the probed directory and do not exclude actions published elsewhere, later versions, or unpublished records. No other declaration, broader fiscal dataset or reserved FY2025 outcomes were accessed.

Place the exact PDFs in a local input folder using the filenames in SOURCE_SHA256SUMS; each source URL is in ACTIONS.json. The Python and JS arithmetic independently reconcile delta-by-date and latest-version-by-date, respectively, not two independent finance records.

```sh
sha256sum -c SHA256SUMS
python3 -I -B extract.py /path/to/source-pdfs | cmp ACTIONS.json -
python3 -I -B reconcile.py | cmp AUDIT.json -
node verify.mjs | cmp VERIFICATION.txt -
```
