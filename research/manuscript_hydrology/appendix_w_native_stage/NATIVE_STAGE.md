# Native candidate: Appendix W on the delivered T43 base

The predecessor development source lacks six navigation or exhibit-list lines added to the distributed T43 source. For the native candidate, take all delivered T43 source bytes, rather than replacing them with the development copy, and append only the [Appendix W fragment](appendix_w.md). The editable candidate likewise preserves all 1,190 prior Word body nodes, adds six distinct bookmark pairs and remaps nine fragment hyperlinks. The 97-page A4 PDF renders the original 95 pages with identical extracted text and full-page pixels (PyMuPDF, 1× sampling) against the delivered PDF. The two new pages (96–97) were read visually at 1.3× for layout, line flow and mathematical legibility. This is a staged review candidate, not a replacement handoff or official submission. New appendix discovery via the package landing page and offline viewer integration are still outstanding; native Microsoft Word was not tested.

| Artifact | SHA-256 of tested candidate |
|---|---|
| Delivered input ZIP | d60eee9d123bead4429ea85e9cbf93c57206ae2227333b8c05c88d94e7089a98 |
| Combined Markdown | 1514d979ae08a76891ffaa3a3d016247e7b12ab00ea57a3fa0698dcaa5ef1442 |
| Appendix W fragment | 21a2a4c81ac85217e10dcf79bd795da512cb72d69eba81bec0140ea12cafb94d |
| Staged Word file | 476ef442dbfc574c84bb4a12b3a4919e9ebd2c28646fc9bdbd3d0c0c6a8004a5 |
| Staged PDF | 34359049edd428915284e53c4525b1ab14866ff60d11fcbe57a824d95e665c74 |

From a clean directory containing the delivered ZIP, this README's fragment and the merge script:

```sh
unzip -q 'Thesis Evidence and Timing Revision.zip' -d incoming
(cd incoming && sha256sum -c SHA256SUMS)
{ cat incoming/manuscript/Manuscript_Source.md; printf '\n\n'; cat appendix_w.md; } > Review_Manuscript_Source.md
pandoc -f markdown -t docx --reference-doc=incoming/manuscript/Thesis_T43.docx appendix_w.md -o fragment.docx
python merge_appendix.py
soffice --headless --convert-to pdf --outdir . Review_Candidate.docx
```

LibreOfficeDev 26.8.0.0.alpha0 rendered the staged candidate; native files may have time-dependent container metadata. Recheck bodies, typography, links and math before treating a rebuild as visually equivalent. No model was trained, no claims were promoted and no embargoed outcomes were read.
