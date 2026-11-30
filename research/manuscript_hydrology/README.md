# Optional integrated hydrology and logistics review source

Builds on the exact [funding edition at its source checkpoint](https://github.com/leonmarienga/ML-thesis/blob/70251840d013e727eade37baab91e3709b714928/research/followup_20261128/manuscript_integrated_arrival/edition/THESIS_RESEARCH_FUNDING_EDITION.md). Save that Markdown as a local file and run:

```sh
python build_edition.py THESIS_RESEARCH_FUNDING_EDITION.md rebuilt.md
cmp rebuilt.md THESIS_RESEARCH_HYDROLOGY_LOGISTICS.md
```

Output SHA-256: `3e9ee6191d38e990d0e5f08b34620bb1a9853641d06c481958b1b65956d2c0a3`. Two clean invocations were identical. For rendering, keep the new source beside the prior edition's relative dependencies; this source-only checkpoint does not include Word/PDF. The changes add Chapters 3–6 prose, one table and one source appendix. The existing funding evidence, all six chapters and the prior appendices remain. The negative/missing flood results and case-study limitations are explicit. This is not a revised fixed supervisor package, full retraining, institutional approval or a new model promotion.

## Navigable manuscript and offline preview

A byte-identical [navigable copy beside the inherited assets](../followup_20261128/manuscript_integrated_arrival/edition/THESIS_RESEARCH_HYDROLOGY_LOGISTICS.md) is provided for direct reading. The source hash remains unchanged. A clean staging tree resolved all 33 unique Markdown dependencies (11 graphics and 22 evidence/document targets). Use Python and Pandoc 3.1.11.1 from the repository root:

```sh
src=research/followup_20261128/manuscript_integrated_arrival/edition/THESIS_RESEARCH_HYDROLOGY_LOGISTICS.md
python research/manuscript_hydrology/verify_preview.py . "$src" "${src%/*}/Hydrology_Logistics_Preview.html"
python research/manuscript_hydrology/verify_preview_browser.py "${src%/*}/Hydrology_Logistics_Preview.html" /path/to/pinned/chromium
```

The preview embeds 11 graphics and renders 19 tables and 106 MathML elements. Browser tested offline in Chromium 158.0.8127.0 (from @sparticuz/chromium 158.0.0) with Python Playwright 1.62.0 at 1000×900 and 390×844. Keyboard Appendix J navigation passed, no page errors or outbound HTTP attempts, and 22 file-relative evidence destinations and all internal fragments resolved in the staged tree. External sources still require internet on actual navigation. Two generated HTML files matched exactly. No Word/PDF for this extended edition, screen-reader test, or new modeling validation is implied.
