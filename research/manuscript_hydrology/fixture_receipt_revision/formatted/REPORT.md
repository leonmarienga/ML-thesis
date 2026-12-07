# Word and 67-page A4 proof: Reference Sensitivity and Durable Review

The [separate six-chapter successor source](../REPORT.md) has an editable Word proof and a 67-page A4 PDF. This verifies the rendered evidence and layout without changing the already delivered 65-page parent's Word/PDF, figures, historical benchmark or executed notebooks. The new Ahero table is enclosed on page 34, the reference entries start on page 41, and Appendix V remains a one-page appendix on page 67.

## Checks and reproducibility

[Independent comparison](FORMAT.json) preserved the text of all 1,517 original Word paragraphs in sequence except the edition label, all 11 media bytes, and all 132 native formula objects including their serialized OMML. It verified 34 editable tables and the new exact rainfall cells, 32 internal links for 30 distinct Word headings, and all six new pinned evidence targets in Word and PDF. Every PDF page was present and nonblank. [Visual checks](VISUAL.json) covered all 67 pages in contacts and 16 changed or boundary pages at reading scale. The new table, citations, chapter transitions and appendices remained legible; there were no unintended blank pages.

A second clean Word build and a fresh isolated LibreOffice export matched every PDF page's rendered pixels, extracted text and link annotations. All Word ZIP members matched byte-for-byte except the created and modified timestamps in the core properties. Package bytes differ with the export metadata, so the [rebuild receipt](REBUILD.json) records both the observed verification and the clean-build hashes, not a universal file-identity claim.

## Rebuild and review
1. Use the exact [prior review archive](https://github.com/leonmarienga/ML-thesis/blob/0d9deca17994908da5f4f384ef6368760772ffe1/research/manuscript_hydrology/sampling_objectives_revision/release/REPORT.md). Verify its manifest and rebuild the source with the [separate instructions](../REPORT.md). Preserve the extracted parent.
2. Reconstruct the [prior Word builder](../../sampling_objectives_revision/formatted/REPORT.md) as `prior.py`. Run `python -B -I -S adapt_word.py prior.py build_word.py`, then `python build_word.py PRIOR/evidence revised.md PRIOR/reader-build/resources.json unanchored.docx`. Use the existing `repair_heading_anchors.py`, then export with the bundled LibreOffice Writer PDF filter and a fresh profile. The canonical filenames for this proof start with `Thesis_Reference_Sensitivity_And_Durable_Review`.
3. Run `python verify_format.py NEW.docx NEW.pdf PRIOR.docx PRIOR.pdf ../INSERTIONS.md` and `python visual.py NEW.pdf visual`. For a separate fresh format run use `python compare_rebuild.py INITIAL_DIR CLEAN_DIR` with each proof and its own FORMAT.json.

This is a verified format gate, not yet a new private handoff or formal submission. The Word/PDF proof must still be added to the separately sealed review archive with clean extraction and replay. It supports no new operational claim, no funding-model retrain and no human-effect result; all reserved FY2025 outcomes stay closed.
