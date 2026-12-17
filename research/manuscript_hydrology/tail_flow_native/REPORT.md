# Word/PDF successor candidate for the rare-band and flow revision

**Locally staged, not released.** The exact December 17 review ZIP (SHA-256 `9cac5a0f63bda2434e1d72ac0c0ebcc0f8cf7260fe9ac1996e7e50cb1a15079d`) supplied the fixed Word input. The build inserted eight subsections and eight matching contents links from the [first source revision](../tail_evidence_successor/REPORT.md) and [second source revision](../tail_flow_integration/REPORT.md). This preserves all 1,238 original top-level Word body nodes byte for byte on removal of the 31 insertions. Existing exhibits and equations were not rewritten; the new review-load table is editable.

The staged PDF is 100 A4 pages. Clickable entries in the exported contents point to pages 28, 56, 67 and 71 as appropriate for each of eight headings. Eleven new external URLs survived export. Extracted text coordinates were checked within page bounds. A spot-check contact sheet included pages 2, 28, 56, 67, 71 and 72. **Full visual review of changed pages remains open** and is required before release, as are rebuilt package navigation and notebook integration. The delivered 98-page ZIP is unchanged. No funding outcomes, reruns, field claims, participant data or approvals were added.

## Reproduce

Obtain the hash-pinned `Post_W_Review.docx` from the versioned December 17 ZIP and the insert directories from this branch. Use the workspace Python with python-docx, lxml and PyMuPDF; use Pandoc and the authorized bundled LibreOffice headless binary (not assumed to be on PATH).

```sh
python sections.py ../tail_evidence_successor ../tail_flow_integration > sections.json
python integrate.py Post_W_Review.docx sections.json Tail_Flow_Review.docx > native.json
soffice -env:UserInstallation="file://$PWD/lo-profile" --headless --convert-to pdf --outdir "$PWD" Tail_Flow_Review.docx
python verify_pdf.py Tail_Flow_Review.pdf native.json > pdf.json
```

The staged artifact hashes in the receipts identify this run. DOCX/PDF serialized bytes need not be deterministic across hosts or runs; compare structural and layout gates, not only file digests.
