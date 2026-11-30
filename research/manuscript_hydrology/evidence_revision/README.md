# Integrated evidence revision (source only)

This additive revision to the six-chapter hydrology and logistics manuscript integrates the Saint Helena archive diagnostic into Chapters 3–5, with Table T21 and Appendix K. It also distinguishes targeted Batch 5/11 CPU-dispatch reproduction from the separate open FY2022 precision gate, and scoped reader-side rehearsal from clean model training. It does not replace the delivered Word/PDF ZIP or the fixed supervisor copy.

## Rebuild

From the repository root run:

```bash
edition=research/followup_20261128/manuscript_integrated_arrival/edition
python -I -S research/manuscript_hydrology/evidence_revision/build_evidence_revision.py \
  "$edition/THESIS_RESEARCH_HYDROLOGY_LOGISTICS.md" \
  "$edition/THESIS_RESEARCH_EVIDENCE_REVISION.rebuilt.md"
cmp "$edition/THESIS_RESEARCH_EVIDENCE_REVISION.md" "$edition/THESIS_RESEARCH_EVIDENCE_REVISION.rebuilt.md"
```

The input is hash-pinned. Output was rebuilt twice with identical bytes and rendered with Pandoc to an integrated HTML preview, checking 22 relative evidence targets, unique anchors, 11 embedded figures, 106 math elements and 20 tables. [Verification receipt](verification.json). The revision is not formatted, released, or submission-ready. None of these checks accessed embargoed FY2025 outcomes or conducted a new fit.
