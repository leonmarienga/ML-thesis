# Evidence Thresholds Revision: six-chapter manuscript source

This is a source revision of the private [Reference Sensitivity and Durable Review edition](https://github.com/leonmarienga/ML-thesis/blob/fe5129c900c414c234fa336250434a67769700d5/research/manuscript_hydrology/fixture_receipt_revision/release/REPORT.md). It updates the six-chapter manuscript without changing the sealed 67-page package, its software or its appendices. It has not been rendered as new Word/PDF, approved by a supervisor, circulated or submitted.

The new Chapter 3 section documents observation-version and receipt admission, proxy-specific calibration, and non-substitutable commodities. Chapter 4 integrates 97 Katrina state-request entries with their join limitations, four exact Montpelier keys with two display/archive disagreements, a five-row exact fictional coverage comparison (Table T24), useful-delivery bounds and the corrected funding reproduction environment. Chapter 5 distinguishes finite issuance from coverage and shows why observable proxy drift and commodity composition matter. Chapter 6 states the resulting validation requirements. The two new references are the primary OIG source and the original paper on covariate-shift conformal prediction. The new source does not reinterpret frozen Track A, grant decision-time status to archived values, establish an effect on human reviewers or add any signed funding label.

## Rebuild from the previously sealed source

Extract `Manuscript_Source.md` from the exact prior ZIP (archive SHA-256 `d711c8f674d59d77657aa7832419077e4c322e018312d319b0dc29ae1240e98e`; source SHA-256 `86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d`) or reproduce that source from its sealed release instructions. Place the seven exact inputs in an `evidence/` directory with the names and Git object identities listed in [SOURCES.tsv](SOURCES.tsv). No dataset extraction or retraining is required for this source check.

```sh
sha256sum -c SHA256SUMS
python -I -S build.py Manuscript_Source.md INSERTIONS.md revised.md
python -I -S verify.py Manuscript_Source.md revised.md EVIDENCE_THRESHOLDS.patch SOURCES.tsv evidence | cmp - CHECK.json
```

The builder and independent zero-fuzz forward patch produce the same six-chapter source (SHA-256 `be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910`). Reversal reproduces the prior source exactly. Of 530 inherited blocks, two have explicit edits (edition label and an additional table-list item); the other 528 remain exact at the parsed-block level. Three subsections, 14 paragraphs and one data table are added; 11 figures and 26 Pandoc math nodes are unchanged. All seven source receipts and twenty numeric table cells are checked. A forced source or evidence byte mutation is rejected. The scoped count is for the Markdown/Pandoc representation, not the native Word mathematical object count. Formal submission gates, full retraining and new format/browser proofs remain separate.
