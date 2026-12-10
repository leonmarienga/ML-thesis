# Evidence Units and Validation: editable Word and 77-page A4 proof

The separately versioned six-chapter manuscript now has an editable Word proof and matching A4 PDF. The sealed 75-page Evidence Admissibility package is unchanged. This is a review-formatting checkpoint, not a new portable release or university submission.

- The Word package retains 1,726 inherited paragraphs in order after normalizing the edition label, all 39 inherited tables, all 11 byte-identical figures and all 144 inherited native math objects. Three additional native formulas bring the total to 147.
- T29 is one editable table, with all six evidence rows checked against the source and one table inventory entry. The intact table and its six actionable evidence links are on page 41. The additions to methods, discussion and conclusion appear on pages 22, 48 and 50. All 32 internal links and the six chapter bookmarks remain valid.
- Two independently generated Markdown inputs and separate clean Writer profiles produced identical pixels, text, outlines and links across all 77 pages. The Word payloads matched except for core timestamps. Every page was inspected in an overview and the changed sections were inspected at reading scale. Exact first-build hashes and locations are in [FORMAT.json](FORMAT.json).
- The formatting work adds no observed effect, funding target, promoted model or FY2025 outcome access. The separately verified T29 notebook remains a scoped replay, not a full retraining.

## Rebuild

Reconstruct the exact predecessor Word builder using the [Evidence Admissibility recipe](../../evidence_admissibility_revision/formatted/REPORT.md), then reconstruct both Markdown inputs from the [Evidence Units source recipe](../REPORT.md). Use the same pinned figure resources and heading-anchor repair. The verified predecessor DOCX has SHA-256 d67f51d64f11616bf0f8920b4b28349baa95170ad859807b835b5cf4fdb0a442. The generated Word builder has SHA-256 b1d4f9504a3dce1b8e5da8e2a991bb5eaca9eff54d7a8735cf8b37627bb889cd.

```sh
python -I -B adapt.py admissibility-builder.py t29-word-builder.py
bash render.sh t29-word-builder.py first.md "$ASSETS" resources.json "$ANCHOR" first Thesis_Evidence_Units_and_Validation
bash render.sh t29-word-builder.py second.md "$ASSETS" resources.json "$ANCHOR" second Thesis_Evidence_Units_and_Validation
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B verify.py "$PARENT_WORD" ../RESULTS.md first second > FORMAT.json
"$CODEX_PRIMARY_RUNTIME_PYTHON" -I -B visual.py first/Thesis_Evidence_Units_and_Validation.pdf visual FORMAT.json
```

The render wrapper is the preserved Decision Assurance wrapper (SHA-256 d27550148d4076af6487e2ee538cb0097944fec38566de00298329c29fb48b5e). The binary proofs are not stored in Git by this commit. Seal a separate portable package and verify a clean extraction before replacing the existing distribution copy.
