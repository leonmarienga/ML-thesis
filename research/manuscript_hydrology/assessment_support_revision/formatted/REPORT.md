# Evidence Support and Oversight: editable Word and 80-page A4 proof

The exact [T31 source revision](../REPORT.md) now has an editable Word and matching 80-page A4 PDF proof. The two new tables are editable; all inherited Word paragraphs, tables, figures and native formulas were checked. The earlier 77-page Evidence Units and Validation release remains the complete delivered package with its notebook and demos.

- Word verification preserves 1,758 inherited paragraphs in order after normalizing only the cover's edition label, 40 inherited tables, 11 exact figure payloads and 147 inherited native math objects. The new proof has 42 tables and 152 native math objects.
- T30 and its four evidence links are on page 43; T31 and its five links are on page 44. Both tables remain intact and are also recorded in the list of tables. Page 43 leaves extra space to keep T31 together. All 32 internal destinations resolve; all six chapter bookmarks remain.
- Two separate Writer profiles using independently generated identical source inputs produced the same page pixels, text, outlines and links on all 80 pages. Word payloads were equal after normalizing core timestamps. All pages were inspected on overview sheets; the changed sections and tables were inspected at reading scale.
- A compact manuscripts-only ZIP was built twice with identical bytes and passed all four payload checks in a fresh extraction. It was saved in the author's Library and read back byte-for-byte. SHA-256 `adc3a6ec0c7553905fd7c1b952e00c9ce773e74fac7ead3d4f5092e0f2d1fef8`, 5,734,648 bytes. The compact ZIP contains neither the scoped notebooks nor the demos or datasets and does not supersede the existing full release. Nothing was sent to a supervisor or submitted.

## Rebuild

Use the exact previous [T29 formatter](../../evidence_units_revision/formatted/REPORT.md) with SHA-256 `b1d4f9504a3dce1b8e5da8e2a991bb5eaca9eff54d7a8735cf8b37627bb889cd`, preserving its `render.sh`, pinned figure manifest and heading-anchor fix. Use the two independently reconstructed T31 Markdown sources under the [source recipe](../REPORT.md). The generated formatter SHA-256 is `7016e0d63262d3013d13e86bccce35a2415434f8f50174d6e56782601776ce18`.

```sh
python -I -B adapt.py t29-builder.py t31-builder.py
bash render.sh t31-builder.py first.md "$ASSETS" resources.json "$ANCHOR" first Thesis_Evidence_Support_and_Oversight
bash render.sh t31-builder.py second.md "$ASSETS" resources.json "$ANCHOR" second Thesis_Evidence_Support_and_Oversight
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B verify.py "$T29_DOCX" ../../mission_visibility_revision/RESULTS.md ../RESULTS.md first second > FORMAT.json
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B visual.py first/Thesis_Evidence_Support_and_Oversight.pdf FORMAT.json visual
python -I -B compact.py first FORMAT.json proof.zip
```

`ASSETS` is the predecessor release's extracted `evidence` directory. The exact ZIP read-back is for the recorded native files in [FORMAT.json](FORMAT.json). The toolchain can change metadata timestamps across builds, resulting in different byte hashes even when pages and the document payload comparison pass. No new fitting, institutional clearance or actual-helpfulness claims were made.
