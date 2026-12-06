# Warning Clock and Gauge Evidence: portable supervisor-review package

This separate six-chapter review package includes the [tested 64-page A4 PDF and editable Word](../formatted/REPORT.md), an offline illustrated reader, six unchanged demos and four unchanged executed Appendix S/T/U/V notebooks. Chapters 3–5 distinguish the selected and fixed-calendar Nashville checks from the Stawamus observation discrepancy. The package has pinned source summaries for the added research, and does not redistribute the Stawamus bulletin PDF. The earlier [Warning Timing and Relief Conclusions package](https://github.com/leonmarienga/ML-thesis/blob/8f822401cf249e9fc6845e53694b630df9ec841b/research/manuscript_hydrology/timing_reserve_revision/synthesis/release/REPORT.md) remains unchanged.

## Verification

- The [archive receipt](ARCHIVE.json) records 12,147,560 bytes, SHA-256 `cf7507548b7b7db49fd527b1aa9bbbfb3dc4f24cb7d026e7ef8a82c143a24541`, and 380 verified entries plus the checksum manifest. Two independent builds from the same inputs matched exactly. 353 members match the previous edition, including all six demos and all four complete appendix-notebook directories and evidence. A mutated staged guide was rejected before output.
- Clean extraction reproduced six source generations with both builders and zero-fuzz patches. The four archived notebook output streams matched the standard-library runs; the executed notebook files were carried forward byte-for-byte. See [replay receipt](REPLAY.txt). This verifies the packaged evidence and manuscript, not end-to-end model retraining.
- Rebuilding the revised reader from clean extraction reproduced its exact bytes. At desktop and two phone widths it displayed 11 figures, 33 tables and 132 MathML objects; 32 internal links resolved, and the keyboard navigated to Appendix V. No page or network errors or whole-page overflow were observed. See [browser receipt](BROWSER_CLEAN.json). All extracted hashes still matched after verification.

## Rebuild

Build the exact staged inputs listed in [ADDITIONS_SHA256SUMS](ADDITIONS_SHA256SUMS) using the source and proof instructions. Adapt the prior edition's synthesized HTML builder with `python -B -I -S adapt_html.py PRIOR_BUILD_HTML.py build_html.py`, then build the offline HTML using the same pinned figure root and resource manifest. The [stage recipe](stage-release.sh) maps the local working layout; map the published underscore-named evidence folders to the same local input names when reconstructing from GitHub. Exact package reproduction uses the original rendered files; arbitrary Word re-exports can change binary metadata.

```sh
bash stage-release.sh CLOCK_WORK_DIR STREAMFLOW_WORK_DIR PRIOR.zip new-stage
python -B -I -S package_review.py PRIOR.zip new-stage NEW.zip
unzip -q NEW.zip -d empty-clean-directory
cd empty-clean-directory
sha256sum -c SHA256SUMS
python -B -I -S replay-portable.py
```

The included [read-first guide](READ_FIRST.txt) explains scope and navigation. No verified warning sensitivity, public receipt, prospective funding improvement, field effects or human treatment effects are claimed. This is not a formal university submission. Frozen Track A and the 143 reserved FY2025 outcomes remain untouched.
