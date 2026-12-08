# Evidence Thresholds Revision: verified supervisor-review archive

**Canonical archive:** `Thesis Evidence Thresholds Revision.zip`, 12,695,037 bytes,
SHA-256 `0a50642ca3d46a2d259729a3ce7f1edbec18750c084019fd00fa0ea2c5426ef0`.
The separate 67-page archive remains unchanged. This is a technical review
candidate, not a university submission. A private stored copy was read back and
matched byte-for-byte. Distribution is separate from this build record.

## Contents and evidence

- Integrated six-chapter manuscript: editable Word, 69-page A4 PDF, and illustrated
  offline reader. Word contains 132 native equations, all 11 figures and 35
  editable tables. The predecessor Word/PDF was not renamed and reused.
- All 466 payloads verified. Of these, 421 are unchanged from the exact parent,
  including all 182 protected Appendix S/T/U/V and demo files. The two fictional
  workflow screenshots are unchanged. Seven new receipt files match pinned Git
  blobs. The six runnable offline demos are not a live system.
- Fresh extraction reproduced the archived reader exactly and retained all 32
  internal links. Three offline widths passed. All six demos opened with the
  expected headings and no remote requests or script errors at desktop and mobile
  sizes. Existing checks also matched 2,835 reserve placements and 1,728 service
  plan rows across three widths.
- Fresh extraction rebuilt nine source editions with zero-fuzz patch checks and
  replayed seven standard-library cells each for the four executed Appendix S/T/U/V
  notebooks. Two inherited Pandoc AST math-fallback warnings do not change the
  source comparison; this edition's separate HTML proof reproduces all 132 MathML
  objects. This is an archive replay, not full retraining or participant research.
- Two independent package writes matched byte-for-byte, and a separate reader
  validated both rosters and every digest. A changed allowlisted file and an extra
  staged file were both rejected.

## Recreate or verify

Use the exact [67-page parent seal](https://github.com/leonmarienga/ML-thesis/blob/fe5129c900c414c234fa336250434a67769700d5/research/manuscript_hydrology/fixture_receipt_revision/release/REPORT.md)
and the already checked source, [format proof](../formatted/REPORT.md) and
[reader build](../reader/REPORT.md). With this directory's scripts:

```sh
bash stage-release.sh /path/to/local/decision_thresholds_revision "$parent" "$stage"
python -B -I -S package_review.py "$parent" "$stage" "$archive"
python -B -I -S audit_release.py "$parent" "$archive"
bash check-package-mutations.sh "$parent" "$stage"
```

Extract the archive into an empty directory, check `SHA256SUMS`, run
`python -B -I -S replay-portable.py` there, and optionally use `clean-check.sh` with
the extracted directory, an empty receipts directory, Pandoc, Python and lxml,
Playwright Core, Chromium and Poppler. The source and format proofs document the
pins and software scope. Exact release metadata and proof outputs are next to this
report; the ZIP's own manifest records each included file.

The original 91.01% retrospective Track A figure is preserved, not promoted as an
operational forecast; the 143 FY2025 outcomes remain unopened. The new evidence
does not add independent, comparable signed funding targets, field calibration,
human-subject evidence or institutional approval. Scientific extensions can proceed
independently of this archive.
