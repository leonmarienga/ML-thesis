# 108-page review candidate: table refinement and exact reader map

Refined two newly added Word tables without altering any reported number or 1,339 other body nodes. The streaming-transfer result uses wider scope and interpretation columns, and its errors, missing scores and interpretations are readable on p. 61. The software/test table now begins and ends on p. 62 instead of breaking across pp. 61–62. Both pages were visually inspected at 1.5× raster scale. The page count remains 108. All twelve new contents destinations, twelve source links and 108 folios verified; Figure F6 remains on p. 32 and Appendix W spans pp. 107–108.

The new [reader map](REVIEW_MAP.md) verifies 70 unique body anchors: 58 inherited and twelve added. Forty-eight of the inherited locations moved versus the delivered 104-page edition. A body-only raster comparison finds 60 exact page matches to that older render and 48 nonmatching pages. Relative to the unrefined 108-page candidate, only pages 61–75 changed. These are layout comparisons, not claims of improved research or complete visual review. Release requires validation of all remaining nonmatching pages, matching offline evidence/notebook/ZIP, and private handoff. No package has replaced the delivered one.

## Reproduction

Use [the exact prior native staging recipe](https://github.com/leonmarienga/ML-thesis/blob/c20b7f619882344d50969db5f657cb0fa876cc8e/research/manuscript_hydrology/comparison_native_stage/REPORT.md), the fixed 104-page private ZIP and its PDF. Run the bounded Word refinement, re-export through LibreOffice, and verify:

```sh
python3 refine_layout.py Comparison_Review_Candidate.docx Comparison_Review_Refined.docx > refined_native.json
soffice -env:UserInstallation="file://$PWD/lo-refine" --headless --convert-to pdf --outdir "$PWD" Comparison_Review_Refined.docx
python3 prior_pdf.py Comparison_Review_Refined.pdf native.json > refined_pdf.json
python3 locate_refined.py OLD_104_PAGE_ZIP Comparison_Review_Refined.pdf native.json
python3 compare_layout.py Paired_Support_Repaired.pdf Comparison_Review_Candidate.pdf Comparison_Review_Refined.pdf > layout.json
```

The resulting receipt identifies the exact stored layout; PDF/Word serialization can vary across runtimes. Manuscript source, models, frozen Track A and FY2025 embargo unchanged. No participant or field evaluation.
