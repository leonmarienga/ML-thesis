# Post-Appendix-W native manuscript candidate

Status: implemented and locally staged; not released. The previously delivered Appendix W review ZIP is unchanged. This is a formatting/integration checkpoint, not new experimental evidence or approval for submission.

The input is the exact Appendix W DOCX (SHA-256 asserted in the builder) plus the four approved Markdown insertions in [the source revision at f44fa93](https://github.com/leonmarienga/ML-thesis/tree/f44fa93fc667f1e9c26986f6970cbc9cc581d694/research/manuscript_hydrology/post_w_source_revision). The native build adds 13 body blocks across four insertion sites and four contents entries. Removing the 17 inserted nodes from the output reproduces all 1,221 original Word body nodes byte for byte. No existing paragraph, exhibit, appendix or reference is replaced. Pandoc generates six editable Word equations; the merge checks style IDs and remaps five pinned external evidence URLs.

Build with the bundled Python runtime containing python-docx and lxml, with Pandoc on PATH:

```sh
python integrate_native.py Thesis_Appendix_W.docx sections.json Post_W_Review.docx > native.json
# Use a dedicated LibreOffice headless user profile and export Post_W_Review.docx to PDF.
python verify_pdf.py Post_W_Review.pdf native.json > pdf.json
```

The staged PDF is 98 A4 pages. Its four new contents hyperlinks land on pages 27, 54, 65 and 69. All five evidence URL destinations survived the export. A text-box bounds scan covered every page, and a rendered contact sheet was inspected for the contents and new section starts. This does not substitute for full-size inspection of every reflowed page; do that before any delivery. JSON hashes identify the particular test artifacts, not a promise of byte-identical DOCX/PDF serialization across runs.

Next release gate: supplement the archived-replay notebook with the exact new fixtures; rebuild and verify the standalone package offline; inspect the reflowed native manuscript before distribution. No historical model retraining, participant study, field claims or FY2025 outcomes were used here.
