# Stage the optional thesis source edition

The optional six-chapter allocation follow-up is intentionally reproducible as Markdown and does not overwrite the fixed supervisor edition. The exact upstream source preserves an inherited Appendix B figure marker that the supervisor Word/PDF build resolved during rendering. This helper replaces the marker only in a staged copy with the original archived frontier image, resolved by commit and checksum. It changes no prose, numeric results or research artifacts.

## Run

1. Reconstruct the exact full [allocation source variant](../manuscript_allocation_annex/README.md).
2. Use Python 3.12, Git and Pandoc 3.1.11.1. Provide an authorized checkout containing the fixed supervisor commit and its files. If a partial Git clone is used, Git may fetch missing public source blobs.
3. Run `python stage.py /path/to/THESIS_ALLOCATION_FOLLOWUP.md /path/to/ML-thesis fresh_stage`. The output directory must not exist.
4. Compare `fresh_stage/source_manifest.json` to the tracked manifest.

The staged copy contains all 11 directly referenced images, 26 unique relative dependencies in total, and checks the internal heading anchors. It does not bundle links one or more documents away, verify external sites or section fragments of other files, run models, or render or certify Word/PDF. The dependency manifest records exact byte hashes and a fixed source commit. No protected outcomes are needed.

For a separate offline file-set, hash and image-format check, run `python verify.py fresh_stage source_manifest.json`. Two staged builds were byte-identical, and a changed source input failed before creating output.
