# Joint Baseline: editable Word and 73-page A4 proof

The separately versioned [six-chapter Joint Baseline manuscript](https://github.com/leonmarienga/ML-thesis/blob/7868e1a7c07288625fd6f3c75b8f648873d13fbf/research/manuscript_hydrology/joint_baseline_revision/REPORT.md) has an editable Word proof and a 73-page A4 PDF. Both are formatting proofs, not a sealed archive or university submission. The 70-page Decision Assurance edition already shared for review stays unchanged. The separately executed [Table T27 notebook](../notebook/REPORT.md) is ready for packaging with this revision.

## Verified proof

- The OOXML check retained all 1,642 inherited paragraph texts in order with only the edition label normalized. All 36 inherited tables, 11 exact figure payloads, 132 inherited native formula objects and 32 internal links remain. Tables T26 and T27 are native editable tables with all cells compared against source. Six added equations are native Word math, bringing the total to 138.
- Both evidence tables and all eight corresponding report links are on PDF page 38. The new archive DOI is actionable on page 21. The bibliography begins on page 47; Appendix V remains intact on page 73.
- Two independent clean LibreOffice profiles produced identical page pixels, text, bookmarks and links across all 73 pages. Word ZIP member content only differs by core dates, if at all. Page-image review used an all-page contact sheet plus reading-scale images of the new math, table, discussion and end matter. A duplicate T25 inventory entry spotted in the first layout was removed; only page 3 changed at the pixel level and that page was checked again. Existing appendix ordering and research-review style were preserved.
- [FORMAT.json](FORMAT.json) records the exact canonical first build hashes and structural checks. No field claim, human experiment, funding retrain, or FY2025 outcome access was introduced.

## Recreate the proof

Start from the [Decision Assurance Word builder recipe](https://github.com/leonmarienga/ML-thesis/blob/609d0e71e94e6b267b251934f81d89bb10347957/research/manuscript_hydrology/decision_assurance_revision/formatted/REPORT.md). Reconstruct the earlier `decision-builder.py` and the sealed parent Word for verification. Reconstruct the Joint Baseline Markdown independently twice using the linked manuscript recipe. Provide the unmodified figure/supporting-file paths using the same evidence root and pinned figure manifest.

| Rebuild input | SHA-256 |
|---|---|
| Decision Assurance Word builder | `408192d24ac79e5a65251ca8e349298a65d8d671255b72f914f8071c546d7a46` |
| Adapted Joint Baseline Word builder | `c3bf7674c478f6dd3f0e4f7932b525150dd793205ad06506c4e5b6095ab46cac` |
| Prior render wrapper | `d27550148d4076af6487e2ee538cb0097944fec38566de00298329c29fb48b5e` |
| Figure manifest | `404cf35c7ca3a84d4e157b9f6a5f81e9bfb9370ecb9e0c46964f7ac8c80093d6` |
| Word heading-anchor repair | `8c2cd2fd4646c1456d74d9b5a709dc7cef7131406505c3f08516a9de58e88b9e` |

```sh
python -I -B adapt.py decision-builder.py joint-builder.py
bash render.sh joint-builder.py first.md "$ASSETS" resources.json "$ANCHOR" first Thesis_Joint_Baseline_Revision
bash render.sh joint-builder.py second.md "$ASSETS" resources.json "$ANCHOR" second Thesis_Joint_Baseline_Revision
python -I -B verify.py "$SEALED_PARENT_DOCX" "$RECORD_RESULTS_MD" "$BASELINE_RESULTS_MD" first second
python -I -B visual.py first/Thesis_Joint_Baseline_Revision.pdf visual
```

Same-stack comparison is in [verify.py](verify.py). A fresh Word or PDF generation can vary in metadata; this does not relax future archive checksum verification. Complete the clean release and final delivery checks separately.
