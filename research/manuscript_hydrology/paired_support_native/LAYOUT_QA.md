# Layout audit of the 103-page successor

**Hold for release.** Baseline PDF SHA-256 `1e376d9754bbbebb6c9f30ef331d573c9bca139f9f1454621fd8ef1c7ffefe0b`; candidate PDF SHA-256 `1a38e53b3050e8b74a67983b8d2a5869d2b596a38b2542bdbacbaf3110ff0cdc`. The existing PDF layout audit rendered every page from both PDFs at 108 dpi, above the page-number band. Of 103 candidate pages, 41 body rasters matched a baseline page exactly; 62 changed. The footer check confirmed all 103 printed page numbers. See the per-page receipt. Raster equality is not PDF object equality or proof of link navigation; six new destinations and nine new external targets were checked separately during staging.

## Release findings

- **New regression:** F6's image and the first two caption lines appear on p. 30, but its remainder starts p. 31. In the baseline the caption was intact on p. 29. Restore a single caption with its figure; verify the next table has not acquired an orphan header. The image and text are present; the problem is readability.
- **Inherited navigation debt:** Word contents still end at Appendix V. A new package needs a correct direct Appendix W destination, alongside regenerated PDF page locators. The existing 100-page standalone package already links W from the landing page.
- The new accounting/cadence table on pp. 57–58 repeats its column headers and does not lose content at the break. Targeted contact sheets were reviewed; changed pages still need final visual sign-off after any reflow. The correct release gate is not “all pages have text.”

Reproduce the all-page comparison with the inherited `compare_layout.py` (pinned in the tail-flow native directory), using the 100-page and 103-page PDFs in that order, then inspect grids and extract the F6 caption across pp. 30–31. This is a packaging audit and does not open outcome data. Keep the previously staged archive unchanged for the separate daily report.
