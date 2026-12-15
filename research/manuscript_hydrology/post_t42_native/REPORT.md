# Post-T42 Word and PDF candidates

The new revision was built by inserting the four verified sections into the exact sealed T42 Word document and adding four contents links and the T43 table-list entry. This does not replace the T42 author handoff. The Word candidate retains every one of 1,170 original document body elements in sequence and keeps the 11 drawings, 45 inherited tables and 173 inherited math objects. It adds one table and two native math objects. The A4 PDF renders to 95 pages, with the four new contents destinations verified on pages 27, 53, 64 and 68.

Table T43 initially split a prose row across pages. The corrected candidate keeps complete rows together and repeats the header on the continuation. The corrected pages 53–54 were both inspected at reading scale. No full visual review of the remaining pages, Windows Word test, release ZIP acceptance, or supervisor receipt is claimed. The binary hashes in the receipt identify the local candidate, not a byte-identical build promise across Office versions or timestamps.

## Reproduction

Start with `Thesis_T42.docx` from the sealed review package and recreate `Next_Manuscript.md` using the [pinned navigation revision](https://github.com/leonmarienga/ML-thesis/blob/6419321370548df6aaac563719614c0c7a35ebcb/research/manuscript_hydrology/post_t42_navigation/REPORT.md). Both exact input hashes are enforced by the builder. Use Python with python-docx, lxml and pypdf, Pandoc 3.1.11.1, and LibreOffice. Then run:

```sh
python -BI build_native.py sealed.docx Next_Manuscript.md Candidate.docx
soffice --headless --convert-to pdf --outdir . Candidate.docx
python -BI verify_native.py
```

The native files are staged, not distributed. Full page review, updated page map and a separate package check remain. No historical funding result, embargo or institutional status has changed.
