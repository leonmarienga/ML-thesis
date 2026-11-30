# Integrated hydrology and logistics review edition

This optional, separately versioned edition adds the retrospective streamflow comparison, one archived short-range metadata check and the road eligibility demonstration to the earlier funding edition. The prior fixed supervisor package and the funding-only optional edition are unchanged.

The editable DOCX and matching 38-page A4 PDF contain six chapters, Appendices A–J, 19 tables and 11 figures. The editable source contains 106 native Word math objects, and 22 distinct inherited evidence links are pinned to the exact GitHub snapshot. Other primary citations were retained. The production build wraps T19 funding values at slash separators without changing them. Visual review covered the page sequence and inspected T20, the access-vintage discussion and Appendix J in detail. An initial layout produced a page with an isolated continuation paragraph; the final rendering allows Chapters 4–5 to flow naturally, with the continuation resolved. The final structural verifier checks text bounds and consecutive page numbers, citation pins, figure counts and exact extracted key metrics.

The review ZIP contains the editable and reading copies, the scope-limited executed funding verification notebook, a tested interactive local viewer, and checksums. The notebook verifies archived funding evidence and does not cover every new source or retrain models. The viewer is a browser-tested demonstration, not a dispatcher or human-participant study. The verification receipts and exact compiled manuscript source are available from the preceding checkpoints. University formatting approval, full clean model replay, actual dispatch evidence and actual participant validation remain separate. No reserved FY2025 outcome was accessed.

Rebuild with the pinned repository and working Pandoc 3.1.11.1, Inkscape and LibreOffice:

```sh
python research/manuscript_hydrology/build_integrated_word.py . Hydrology_Logistics_Research_Edition.docx
# Render the Word artifact and retain the PDF from a supported local LibreOffice build.
python research/manuscript_hydrology/verify_integrated_format.py Hydrology_Logistics_Research_Edition.docx Hydrology_Logistics_Research_Edition.pdf
```

See [exact format checks](formatted-qa.json), [production receipt](production-build.json), and [package hashes](review-package.json).
