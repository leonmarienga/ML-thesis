# Final layout audit for the 108-page review candidate

The draft's page-body audit found one material issue: Figure B1 and its caption fell on adjacent pages. The bounded Word patch changed only two pagination nodes, using the earlier F6 grouping convention. It preserves 1,339 other body nodes, the document text, and the exact Markdown source. The Appendix B heading, figure, axes/colorbars and caption are together on p. 83; the preceding page ends with complete Appendix A text. F6 remains together on p. 32. This does not revise research.

## Render coverage and exact file

- Final PDF SHA-256: `580c970cba49055fff99042264b2b90ff294f92397ab70ed2a3dbd5cb9ddc592` (108 pages). Editable Word: `33dae484df97245d1148e3cbd5925581bac2f8c56a287391c0d78877371da6f3`.
- 60 rendered bodies match the prior inspected 104-page release at 1.5×, excluding printed folios. Before the B1 change, all 48 nonmatching bodies were visually inspected in three partitions. The B1 grouping changes only pages 82–98; every one was visually reinspected at 96 or 145 dpi. All other audited bodies retained exact hashes.
- Final nonmatching page coverage: pp. 2–8, 30–31 and 60–69 viewed at 96 dpi; pp. 70–81 unchanged from the 145-dpi pass; final pp. 82–89 at 145 dpi and 90–98 at 96 dpi. Root also reviewed pp. 82–83 at 1.5×. The carryover table from 89 to 90 repeats its header and retains its rows. No clipped or lost text, caption breaks, overlapping tables or illegible equations were observed in the reviewed scope. Under the institution's template, the list of tables and reference order may require editorial changes; that is separate from raster QA.
- All 108 folios, twelve new contents destinations, twelve embedded evidence source links and 71 unique [reader locators](REVIEW_MAP.md) verified. The additional locator links Figure B1 directly.

## Reproduce this layout pass

Start with the [refined 108-page Word/PDF](https://github.com/leonmarienga/ML-thesis/blob/2683af5c92ff8a040acaeec4d6f7b98069e49866/research/manuscript_hydrology/comparison_native_refinement/REPORT.md) and original 104-page ZIP. From the same workspace run:

```sh
python3 group_b1.py Comparison_Review_Refined.docx Comparison_Review_Layout.docx > b1_native.json
soffice -env:UserInstallation="file://$PWD/lo-layout" --headless --convert-to pdf --outdir "$PWD" Comparison_Review_Layout.docx
python3 prior_pdf.py Comparison_Review_Layout.pdf native.json > b1_pdf.json
python3 audit_b1.py Comparison_Review_Refined.pdf Comparison_Review_Layout.pdf > b1_layout.json
python3 locate_final.py OLD_104_PAGE_ZIP Comparison_Review_Layout.pdf native.json
```

Layout cleared for this render, not a complete new review package. Reconcile the evidence notebook, examples and archive before delivery. No package sent, institutional filing, participant or field validation, or FY2025 access. Frozen Track A unchanged.
