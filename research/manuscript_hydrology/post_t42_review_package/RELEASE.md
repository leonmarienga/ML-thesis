# Evidence and Timing Revision: supervisor-review package

The self-contained ZIP has a six-chapter, 95-page PDF, editable Word manuscript, versioned Markdown, page map, offline receipt-viewer and Migori evidence examples, an executed Jupyter evidence notebook, and the pinned post-T42 supplement. Extract the ZIP and start with `START_HERE.html`. Earlier sealed editions remain separate; this ZIP does not duplicate their binaries. This is a research review package, not a submission or actual emergency operations system.

Two builds had identical archive bytes. Fresh extraction matched all 63 payload hashes, regenerated the five-cell notebook transcript, replayed the viewer's sample JSON, ran the selected next-edition supplement and opened the three HTML entry points offline at 390 and 1180 CSS px. No errors or network requests were observed in the HTML entry tests. The copied base notebook replays 20 archived inputs but does not retrain funding predictors, rerun SWMM, verify live roads or evaluate participants. The separately copied supplement exercises the synthetic ledger and unit arithmetic and reruns the small panel's browser checks. No FY2025 outcomes are included.

## Build and replay

Use the exact T42 archive, the [verified native candidates and locator data](https://github.com/leonmarienga/ML-thesis/blob/a8bf83b1a90abbe544d53edfb9a6451368e85434/research/manuscript_hydrology/post_t42_visual/VISUAL_REPORT.md), the next source from the navigation recipe, and the [post-T42 supplement staging directory](https://github.com/leonmarienga/ML-thesis/blob/61bf86e5b4859fb9627f4e594aa468396de6403c/research/manuscript_hydrology/post_t42_stage/REPORT.md). Keep the archived evidence paths inside the supplement's `staged` directory. The recorded hashes identify the exact accepted candidates.

```sh
python -BI pack_release.py T42.zip Candidate.docx Candidate.pdf Next_Manuscript.md visual-final.json STAGE Review.zip
python -BI check_bundle.py Review.zip /path/to/python-with-Jupyter /path/to/chromium
```

The validation runner uses Python Playwright, exact tested Chromium 158.0.8127.0, and the prior notebook's pinned Python 3.12.16 Jupyter stack. The review package is staged for author handoff. No supervisor was contacted, no filing occurred, and independent field, prediction and participant gates remain as before.
