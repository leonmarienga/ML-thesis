# Navigation audit of the sealed 108-page supervisor-review edition

**Tested on the exact delivered archive, without modifying it.** Earlier package QA checked the landing HTML and reader locators. This pass addresses the PDF annotation layer and the editable Word version, which have different formats.

| Check | Result |
| --- | --- |
| PDF pages | 108 in two parsers |
| PDF internal GoTo annotations | 67; the two parses agree on the multiset of source and destination pages |
| PDF external HTTPS link annotations | 463; both parses agree on the multiset of source pages and exact URIs |
| PDF source geometry | All 530 annotation rectangles are nonempty and inside their page, covering the center of at least one extracted word |
| Top-level chapter bookmarks | Six, at physical PDF pages 5, 6, 9, 31, 62 and 74; matching chapter heading text extracted at each destination |
| Word bookmark hyperlinks | 67 internal links resolve to unique named bookmarks (218 distinct bookmark names in the document) |
| External URL repertoire | 325 distinct HTTPS target strings; Word and PDF sets agree exactly |

The audit pins the ZIP and records both document digests. It parses raw PDF annotations with pypdf, interprets the PDF again with PyMuPDF, and reads Word's OOXML document and relationships. See [RESULTS.json](RESULTS.json). Run with Python, pypdf 6.21.4 and PyMuPDF 1.26.6:

```sh
python research/manuscript_hydrology/comparison_document_navigation/audit.py "Thesis Model Comparison and Evidence Review Edition.zip"
```

Agreement is structural. This does not evaluate all 67 destination headings semantically, inspect every page visually, open external references, test keyboard/reader workflows in Word or Acrobat, or test the HTML viewer in a browser. This package was not redelivered or superseded. The local Chromium wrapper resolved to a missing binary; the previously noted distinct live-browser and native Jupyter gates remain open. No manuscript text, research results, protected refs or FY2025 outcomes changed.
