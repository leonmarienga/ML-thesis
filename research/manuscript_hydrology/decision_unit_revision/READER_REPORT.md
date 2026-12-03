# Decision-unit and Admission Revision: illustrated offline reading copy

This is a full six-chapter HTML rendition of the [Appendix P source revision](REPORT.md), not a new Word or PDF edition. It can be opened as a single local file: the 11 original figure files are embedded, formulas use native MathML, and the document contains no scripts. The 23 relative evidence-link instances now resolve to the same pinned GitHub revision used for the previous Word build. Following an external evidence link still requires access to its destination; images and manuscript content do not.

## Rebuild

1. Rebuild `revised.md` as in the [source report](REPORT.md). Stage the 11 exact figure files listed in [resources.json](resources.json), under its edition directory, from the pinned figure commit `38db2e465d025232c2841cda2473570e70cb4283`. The manifest also records the Git blob identities of 22 distinct prior evidence files.
2. Run `python -I -S build_html.py revised.md STAGED_ROOT resources.json reading_copy.html | cmp HTML_BUILD.json`. Tests used Pandoc 3.1.11.1. Rebuilding from an isolated tree containing only the 11 figures reproduced the same bytes. Appending a newline to F1 was rejected before a reading copy was written.
3. With local Playwright and Chromium available, run `node check_browser.cjs reading_copy.html`. Set `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` if not using the default module and executable. The [browser receipt](HTML_BROWSER.json) records Chromium 158.0.8127.0 and the passing desktop and mobile checks.

Page-wide overflow initially occurred at 390 px due to native MathML. The final copy keeps long equations and wide tables inside scroll regions. At 1180, 390 and 320 px the browser decoded all 11 figures, found 121 MathML nodes, 27 tables and six chapters, resolved all 26 internal link instances and followed the Appendix P link by keyboard. No page-wide horizontal overflow, external requests or page errors were observed in this test. The Appendix P opening was visually inspected at desktop and mobile width. This is scoped browser validation, not a full accessibility audit or Word/PDF layout validation.

The [51-page review archive](../archive_dependency_revision/formatted/REPORT.md) remains the fixed reviewed Word/PDF and reproducibility package. No installer, new model claim, participant experiment or release rerun occurred in this change.
