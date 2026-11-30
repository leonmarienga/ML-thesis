# Consolidated six-chapter academic review edition

A new edition integrates the Saint Helena archive diagnostic, the raw HADS observation clock and the limited-confirmation experiment. The edited Markdown, Word and PDF retain frozen Track A as retrospective, the forward study limitations, and the FY2025 outcome reservation. Neither delivered earlier edition has been overwritten.

**Release identity:** `Thesis Consolidated Research Edition.zip` contains 71 files and is 7,087,265 bytes. SHA-256: `a3cfdd315a5f6884bd2fbe6b6ac073f2710d6eccf266a725150021feceb3788f`. The package is held privately for the next daily thesis handoff. The exact formatted Word and A4 PDF hashes are in [format-receipt.json](format-receipt.json).

The PDF and editable Word retain six chapters, eleven appendices, 21 actual Word tables, 11 figures, and 106 native Word math objects. T10 remains a linked companion table rather than an embedded table. The manuscript has 40 numbered A4 pages. All pages were visually scanned as thumbnails; the new table page and the two updated final appendix pages were inspected at reading size. The format verifier checked margins, text, equations and pinned links. It does not verify formal EUL formatting.

The ZIP now contains all 61 allowlisted evidence and bootstrap files needed by the bundled archive reproduction notebook. A fresh extraction without a checkout validated every member hash and reran the notebook to byte-identical output, using the pinned in-process kernel environment. It includes selected archived funding, exact-hour discharge and fictional road-notice evidence only; it does not retrain or reproduce the complete interactive application. The I-40 viewer is byte-identical to the previously browser-tested viewer. It does not make decisions about live routes. The newer HADS and limited-confirmation reports are linked rather than rerun by the notebook.

## Source and formatting

- Previous exact Markdown SHA-256: `375feb11d4c31f40f8c44d3fbc7dc8e3263a5987bfbff7b7c1ab02593331505d`.
- Consolidated Markdown SHA-256: `a06c1911ee586abbede96d258e1123c6f12ca370d8e6d513446dc62924db1ea3`, rebuilt twice with matching bytes.
- Stage checked repository-relative figures and evidence files beside the manuscript, as in the earlier hydrology edition. Run [integrate.py](integrate.py) with the prior and new edition paths, then [build_word.py](build_word.py) with that evidence root and an output DOCX. The formatting build uses Pandoc and Inkscape; render the resulting DOCX with LibreOffice.
- [verify_word.py](verify_word.py) checks the matching Word and A4 PDF for expected structure and printed claims. [package.py](package.py) assembles those exact artifacts, the allowlisted evidence and the earlier byte-identical viewer. Packaged bits are pinned, not a guarantee of a bit-for-bit DOCX or PDF rerender on another OS.

Formal submission, full model retraining and genuine participant evaluation were not completed. No new primary result or experiment was run to prepare the edition.
