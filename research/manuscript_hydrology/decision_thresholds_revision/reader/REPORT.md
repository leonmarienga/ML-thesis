# Evidence Thresholds Revision: offline reader verification

This scope covers the separately versioned six-chapter manuscript's illustrated
HTML reading copy, not the whole review ZIP and not a new research experiment.
The Markdown pin is `be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910`.
Use the canonical proofed Word and PDF from the sibling `formatted/` record.

- Two separate Pandoc 3.1.11.1 conversions are byte-identical:
  `b0303fa4253c9eb35512f08f3c0a666d1b3f23d4b71c8fcb48b3f6df1cd08fb6`.
- The independent DOM audit compares all 34 inherited tables, 132 MathML nodes and
  11 embedded images against the preceding release. Table T24 adds five rows and
  20 checked numeric cells. It is labelled by its visible fictional-study caption.
- 32 internal links resolve to 30 distinct targets, with unique element IDs;
  six added pin links and two added primary references are explicit outbound links,
  not dependencies. All 23 converted legacy relative evidence links are preserved.
- Offline Chromium checks at 1180, 390 and 320 pixels: all images decoded, no
  page or T24 overflow, focused T24, keyboard Enter followed Appendix V, no HTTP
  requests or page errors. This is targeted accessibility testing, not a WCAG claim.
- Five known mutations fail: source, parent builder, new table cell, automatic
  remote dependency and unresolved internal link.

## Rebuild

Use the previous verified archive's `reader-build/README.txt` commands through
creation of `new.py` (the prior builder SHA-256 is checked by the adapter).
With its extracted `evidence/`, `reader-build/resources.json` and
`reading-copy.html` retained, run:

```sh
python -B -I -S adapt_reader.py /tmp/prior/new.py /tmp/threshold-reader.py
python -B -I -S /tmp/threshold-reader.py revised.md /tmp/prior/extracted/evidence \
  /tmp/prior/extracted/reader-build/resources.json /tmp/thresholds.html
python -B check_content.py /tmp/prior/extracted/reading-copy.html /tmp/thresholds.html
CHROMIUM_PATH=/path/to/chromium PLAYWRIGHT_MODULE=/path/to/playwright-core \
  node check_reader.cjs /tmp/thresholds.html
```

The independent DOM checker requires Python lxml. The browser check requires
Playwright Core and Chromium. The generated HTML is staged locally for the review
archive. Neither this proof nor the prior Word/PDF proof claims University
submission readiness, new validation, retraining or FY2025 outcome access.
