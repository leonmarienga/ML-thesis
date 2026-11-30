# Optional funding research review edition

**Status:** formatted optional research build, not a replacement for the fixed supervisor-review package and not an institutional submission. The manuscript remained pinned to source SHA-256 `078369bddb98879ea271579a22f49ec4c2d8342f991b1d9d116c3ad68b128447`. The document-only formatting change gives line-break opportunities between the four dollar values in T19; it does not change amounts, tables, data, analysis or claims.

- **Word and PDF:** editable styled Word and matching 37-page A4 PDF. Six chapters, nine appendices, 18 tables and 11 figures. Nine SVG charts are rendered at 2,200 px for document compatibility, plus two existing PNGs. Word retains 106 native equation objects. The 23 original relative evidence link occurrences resolve to 22 distinct repository links pinned to the exact research snapshot. Terms, models, figures and uncertainty boundaries are retained. No personal signatures, institutional approval, or participant evidence was added.
- **QA:** Rendered Word with the configured deployment of LibreOffice (26.8 dev build) and the document renderer; reviewed all 37 page layouts at overview size and inspected T19, equations, and the final evidence appendix at detail size. Removed an empty forced-break page and small duplicate figure captions, then adjusted numeric wrapping in T19. One final page changed pixel output versus the reviewed v3 candidate; that replacement was inspected. PDF text bounds, all 37 page numbers, 11 image occurrences, currency tokens, appendix trace and native Word equation counts were checked. Word on Windows and institutional formatting remain untested.
- **Package:** includes Word, PDF, the [executed funding notebook](Funding_Edition_Offline_Review.executed.ipynb), format receipt, read-first and hash list. The [package fingerprint](funding-formatted-package.json) and [format QA](formatted-qa.json) identify exact exported outputs. This report does not assert byte identity across independent renderer versions; the underlying [source and ledger rehearsal](FUNDING_EDITION_REHEARSAL.md) was deterministic.
- **Boundaries:** No re-training, new historic outcome, simulation or student participation. No reserved FY2025 outcome was accessed or included. The original 91.01% archival result stays unchanged and is not an operational score. Track A and the earlier supervisor package were not edited. Complete all-model clean verification and EUL requirements remain separate from formatted optional review.

## Rebuild

Use the pinned optional source and dependencies in [funding_review_artifact_sha256.json](funding_review_artifact_sha256.json). Run from a checkout of this research branch using Python with python-docx, Pandoc 3.1.11.1 and Inkscape 1.4 available.

    python research/funding_rl/build_funding_word.py . Funding_Research_Edition.docx
    # Render the document with an installed LibreOffice PDF exporter.
    python research/funding_rl/verify_funding_format.py Funding_Research_Edition.docx Funding_Research_Edition.pdf

The verifier also needs PyMuPDF and lxml. Use a supported Office renderer and repeat the visual checks rather than treating any other PDF export as equivalent. The source package and research outputs are preserved on GitHub; the separately staged private binary package uses its own recorded identity.
