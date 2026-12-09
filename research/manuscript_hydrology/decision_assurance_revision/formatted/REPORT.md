# Decision Assurance Revision: editable Word and 70-page A4 proof

The [integrated six-chapter source](../REPORT.md) now has an editable Word rendering and 70-page A4 PDF. The previously delivered 69-page archive remains the current distributed review candidate. The new proof has not been circulated, packaged as a complete reproducibility release or submitted to the university. It does not change the [separately verified offline reader](../reader/REPORT.md).

An independent Word audit compared the new format against a same-stack render of the exact sealed parent Markdown. It preserved the sequence of 1,604 inherited Word paragraphs (edition label normalized), all 35 inherited tables, 11 figure payloads, 132 serialized native math objects and 32 internal links to 30 headings. It compared all cells of the new eight-row T25 with the pinned Markdown and checked the inserted prose. T25 stays with its caption on PDF page 36 and all nine added evidence URLs resolve from both Word and PDF. The bibliography starts on page 44; Appendix V remains a single page (70). All pages were reviewed in contact sheets and pages 20, 35, 36, 42–44 and 70 at reading scale. All PDF pages have on-page text bounds. The formatting proof preserves the existing research layout, not a university template certification.

A separate zero-fuzz Markdown replay drove a second Word build with a clean LibreOffice profile. Both PDF proofs have exact matching rasters, text, outlines and links across all 70 pages. Word ZIP members matched except the created/modified timestamps in core metadata; PDF byte hashes also differ. See [FORMAT.json](FORMAT.json) and [REBUILD.json](REBUILD.json). The same-stack parent Word/PDF used for the structure comparison are independently regenerated and were not represented as the bytes of the already delivered archive.

## Recreate

Use the source report to recover both exact Markdown files. At source checkpoint `a7c6d88b297f16dbeac3a9391955d2e0765ce933` stage and verify every Git blob in [PARENT_WORD_CHAIN.tsv](PARENT_WORD_CHAIN.tsv). Use the unchanged [heading-anchor repair](../../consolidated/navigation/repair_heading_anchors.py), SHA-256 `8c2cd2fd4646c1456d74d9b5a709dc7cef7131406505c3f08516a9de58e88b9e`, and the reviewed [reader's figure manifest](../reader/resources.json). Asset root must contain the original repository-relative figure paths; prior unmodified archive evidence or exact repository files work. Preserve the originals.

```sh
prev=base.py
for step in scope route timing synthesis clock sampling fixture threshold; do
    python -B -I -S "$step.py" "$prev" "$step-builder.py"
    prev="$step-builder.py"
done
python -B -I -S adapt.py threshold-builder.py decision-builder.py
bash render.sh threshold-builder.py parent.md "$ASSETS" ../reader/resources.json "$ANCHOR" parent Thesis_Evidence_Thresholds_Revision
bash render.sh decision-builder.py integrated.md "$ASSETS" ../reader/resources.json "$ANCHOR" first Thesis_Decision_Assurance_Revision
python -B verify.py parent first ../RECEIPTS.tsv
patch --batch --forward --fuzz=0 -o clean.md parent.md ../DECISION_ASSURANCE.patch
bash render.sh decision-builder.py clean.md "$ASSETS" ../reader/resources.json "$ANCHOR" second Thesis_Decision_Assurance_Revision
python -B compare.py first second
python -B visual.py first/Thesis_Decision_Assurance_Revision.pdf visual
```

Expected threshold-builder SHA-256 `694d3e5a9294f7483eb74f250c72b1de880f201c1af7a950d9a931f73f24aae7`; new builder `408192d24ac79e5a65251ca8e349298a65d8d671255b72f914f8071c546d7a46`. Tools: bundled Python with python-docx 1.2.0, lxml, PyMuPDF and Pillow, Pandoc 3.1.11.1, Inkscape and bundled LibreOfficeDev 26.8. These tests verify research presentation and reproducibility on this stack. No retraining, FY2025 scoring, human data collection or new operational comparison was performed.
