# Episode Integrity and Transfer revision: editable Word and A4 PDF candidate

The six-chapter [Appendix R source revision](../REPORT.md) now has an editable Word and 56-page A4 PDF candidate. Both inherit the source evidence boundaries: no prospective funding validation, operational physical score, field transfer result or human-participant comparison. No formal submission or supervisor acceptance is implied. The 52-page delivered archive remains fixed; these files are not yet a replacement archive.

## What is checked

- A presentation-only transform adds the dated supervisor-review label, navigable Contents entries for Appendices Q and R, and their List of tables entries. All six chapters, 18 appendices, 29 native tables, 11 figure objects and 121 native math objects (20 display) are present. Each of 28 Word/PDF internal links resolves at its heading; those links include the new Appendix Q and R entries. The exact seven Q and four R external evidence destinations are checked in the PDF.
- Tables P1, Q1 and R1 are intact on pages 54, 55 and 56. The A4 extent and nonempty text are checked across all PDF pages. All 56 pages were rendered and reviewed as contact sheets. The updated navigation and both new tables were also inspected at reading scale. The source's historical 830/912 (91.01%) remains explicitly retrospective and the reservation remains unopened.
- [Build receipt](BUILD.json) and [PDF/Word receipt](FORMAT.json) identify the exact accepted local bytes. Dependency versions or archive build metadata can change the bytes of a fresh document rendering; regenerate and verify contents rather than expecting cross-renderer binary identity. The previous offline HTML remains its separately tested source rendition; it does not yet incorporate these presentation-only navigation entries.

## Rebuild and verify

1. Produce exact `revised.md` per [the source report](../REPORT.md); stage exact figures below `FIGURE_STAGE` according to [resources.json](../resources.json).
2. Use the bundled Python environment with python-docx 1.2.0, Pandoc 3.1.11.1 and Inkscape 1.4. Run `python build_word.py FIGURE_STAGE revised.md resources.json unanchored.docx`. Re-anchor with the [unchanged heading repair](../../consolidated/navigation/repair_heading_anchors.py): `python repair_heading_anchors.py unanchored.docx Thesis_Episode_Integrity_Transfer_Revision.docx`.
3. Render with bundled LibreOfficeDev 26.8 headless using writer_pdf_Export. Then use PyMuPDF 1.26.6 and `python verify_format.py Thesis_Episode_Integrity_Transfer_Revision.docx Thesis_Episode_Integrity_Transfer_Revision.pdf q_evidence.json evidence.json`, where the last path is the Appendix R manifest. Review layout in the resulting render. `q_evidence.json` is the exact prior Q manifest blob.
4. Before distribution, assemble the release archive with the validated readers, notebooks and demos and run its clean-extraction checklist. This checkpoint does not claim that those components are all newly rehearsed or that the manuscript was formally filed.
