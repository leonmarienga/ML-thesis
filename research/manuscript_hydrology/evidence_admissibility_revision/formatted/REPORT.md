# Evidence Admissibility: editable Word and 75-page A4 proof

The [six-chapter Evidence Admissibility source](https://github.com/leonmarienga/ML-thesis/blob/5fcf1e6090a63a8bdb7b464ff4d6e2fdde1cbf37/research/manuscript_hydrology/evidence_admissibility_revision/REPORT.md) now has a matched editable Word and A4 review proof. They are not a newly sealed software/reproduction archive or university submission. The earlier 73-page package is unchanged.

- All 1,697 inherited Word paragraph texts stayed in order after normalizing the edition label; the 38 inherited tables stayed in order and all 11 figure payloads matched byte-for-byte. The six new native formula objects bring the total to 144; all 32 internal targets were retained and resolve in the PDF. Chapter outlines and Appendix V survive.
- T28 is a native editable table with all three data rows checked against source, and a single inventory entry. The intact table and its three actionable audit links are on page 40. New primary reference links are on page 50. The chapter and table appear with their text; no clipped cells or orphaned headings were seen in the changed material.
- Two clean LibreOffice profiles matched exactly in page pixels, text, outline and links on all 75 pages. The generated Word files match at the ZIP member level apart from core date metadata, if present. Visual review included all page thumbnails and enlarged cover, inventory, methods, results, discussion, conclusion, bibliography and last appendix.
- Exact first-render hashes, page locations and structure are recorded in [FORMAT.json](FORMAT.json). No new result, participant, operational claim or FY2025 data was introduced in rendering.

## Rebuild

Use the pinned [Joint Baseline Word recipe](https://github.com/leonmarienga/ML-thesis/blob/ea8e6c312dc266409107c2caec4dba4fdb79eeb7/research/manuscript_hydrology/joint_baseline_revision/formatted/REPORT.md) and its existing renderer, assets, manifest and heading-anchor repair. Independently reconstruct the two input Markdown editions from the Evidence Admissibility source link above.

```sh
python -I -B adapt.py joint-builder.py word-builder.py
bash render.sh word-builder.py ED1.md "$ASSET_ROOT" resources.json "$ANCHOR" first Thesis_Evidence_Admissibility_Revision
bash render.sh word-builder.py ED2.md "$ASSET_ROOT" resources.json "$ANCHOR" second Thesis_Evidence_Admissibility_Revision
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B verify.py Thesis_Joint_Baseline_Revision.docx results.md bibliography.md first second
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B visual.py first/Thesis_Evidence_Admissibility_Revision.pdf visual FORMAT.json
```

The generated Word builder hash is `a08ce5c804117f484fe9142ccc48b8699f5d400505733040266371c9fc607c43`. Render comparability allows core timestamp variation only where tested, not changes to output pixels or claims. The DOCX/PDF binaries are not placed in Git by this commit: maintain the sealed 73-page release until the new proof is packaged with its supporting evidence, clean reproduction, and scope notes.
