# Six-chapter source revision: decision evidence and verification bounds

The revision adds §3.17, §4.17, §5.10, a concluding paragraph and Appendix S without removing any previous block. Table S1 anchors five bounded conclusions in seven exact evidence objects: a fixed-roster monetary reversal, a documented warning and unmatched gauge, a synthetic internal-state ambiguity, demand-dependence effects on prepositioning with an offline module, and a fictional missing-score randomization test. The outcomes are deliberately not pooled. The existing six-band methodology, historical baselines, prior results, figures and bibliography remain intact.

A rainfall alert and a plotted regional stage do not verify a local decision cutoff. Complete cases do not represent the full episode or session roster by default. Matching marginal demand risks does not identify joint shortage or a fair policy. Neither the manuscript update nor the stand-alone prototype promotes a funding model, calibrates a field forecast, estimates a human benefit, or modifies frozen Track A or the 143 reserved FY2025 outcomes.

## Reproduce

1. Use the exact delivered Markdown (from the [56-page review receipt](../transfer_boundary/release/REPORT.md) or rebuilt via the [Appendix R source](../transfer_boundary/REPORT.md)). The parent SHA-256 is `593cfc10dbb56be7e7e419507f0e71cfbed60cfa42008627bfba32bb64b3f036`.
2. Stage the seven [pinned evidence objects](evidence.json) by repository-relative path, from the stated authorized research commit. Independently reconstruct via the additive patch and the generator:
   ```sh
   python -B -I integrate.py sealed_source.md EVIDENCE_STAGE revised.md
   patch --batch --fuzz=0 -o via_patch.md sealed_source.md EVIDENCE_BOUNDS.patch
   cmp revised.md via_patch.md
   python -B -I verify.py sealed_source.md revised.md | cmp CHECK.json
   ```
3. Use the [Appendix R resource manifest](../transfer_boundary/resources.json), stage the same 11 exact figure files per that manifest, and run `python build_html.py revised.md FIGURE_STAGE ../transfer_boundary/resources.json reader.html | cmp HTML_BUILD.json`. Then `node browser.cjs reader.html` with the Playwright module and Chromium binary selected by `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH`.

The additive patch and clean generator matched byte-for-byte; changing one evidence CSV refused the build. Pandoc AST check preserved all 448 earlier blocks and added 14, verified all six chapters, 30 tables, 11 figures, 26 internal links and the seven exact new links. The full HTML uses the existing appendix math preprocessing, yielding 121 MathML nodes, and rebuilt twice identically. Offline Chromium at 1180, 390 and 320 pixels decoded all images, resolved links, checked the added table and prior keyboard navigation, and showed no width overflow, external requests or page errors. No new Word/PDF, no replacement delivery, no institutional filing and no supervisor approval implied. This independent source version is ready for selective incorporation in a later approved formatted review edition.
