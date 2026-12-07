# Gauge Sampling and Allocation Objectives: portable supervisor-review package

This separate edition contains the complete six-chapter [65-page PDF and editable Word proof](../formatted/REPORT.md), the [offline reader](../reader/REPORT.md), six unchanged offline demonstrations and four unchanged executed Appendix S/T/U/V notebooks. It adds the Cedar Rapids fixed-calendar sampled negative control, the selected Skagit positive control and the fictional comparison of group protection with system-wide allocation performance. The five [source reports](SOURCE_INDEX.tsv) are included as pinned summaries; the archive does not claim to redistribute all raw data.

The [archive receipt](ARCHIVE.json) records 12,279,937 bytes and SHA-256 `59aabcb3dc8b3c013cac2e44040bce69d68d4a31483ea678c1a9c3fc622af24f`. Two independently written ZIPs from the same pinned inputs were byte-identical. The [independent auditor](audit_release.py) verified 405 payload checksums, exact protected bytes (including the six demos and four executed notebooks), 371 unchanged inherited payloads and all five original report blobs. A mutated staged guide was rejected before ZIP creation. The earlier 64-page edition remains intact.

From a clean extraction, the [portable replay](REPLAY.txt) matched seven source generations via builders and zero-fuzz patches, and four archived notebook outputs against their standard-library runs. The executed notebooks carry forward their existing scope; nothing was retrained. The clean reader build was byte-identical; [browser checks](BROWSER_CLEAN.json) passed at desktop and two phone widths, with 11 figures, 33 tables, 132 native MathML nodes, 32 working internal links, keyboard navigation and no page errors or attempted network requests. Every payload remained hash-identical after validation.

## Rebuild

Use the exact [64-page parent package](https://github.com/leonmarienga/ML-thesis/blob/7374fb95b311f2533a6c619c8268fc053490dd00/research/manuscript_hydrology/clock_control_revision/release/REPORT.md). In a separate working directory reproduce the [source](../REPORT.md), [Word and PDF](../formatted/REPORT.md) and [reader](../reader/REPORT.md), then stage the outputs to the paths in [stage-release.sh](stage-release.sh). Use the five pinned source reports exactly as listed in [SOURCE_INDEX.tsv](SOURCE_INDEX.tsv) and the root checklist as of `9770814`; the archive intentionally contains the pre-seal proof checklist and does not claim its own bytes on the inside. The staged files must match [ADDITIONS_SHA256SUMS](ADDITIONS_SHA256SUMS). Exact package reproduction uses the actual observed Word/PDF bytes; Office versions and export timestamps can change those files.

```sh
bash stage-release.sh WORK_DIR PRIOR.zip NEW_STAGE
python -B -I -S package_review.py PRIOR.zip NEW_STAGE NEW.zip
python -B -I -S audit_release.py PRIOR.zip NEW.zip
unzip -q NEW.zip -d EMPTY_DIR
cd EMPTY_DIR
sha256sum -c SHA256SUMS
python -B -I -S replay-portable.py
```

Follow [READ_FIRST.txt](READ_FIRST.txt) for navigation and scope. The archive is ready for private supervisor review, not a formal university submission. It does not establish warning receipt, operational forecast skill, an improvement on independent catastrophic funding records, relief outcomes in the field, or human treatment effects. Frozen Track A and the FY2025 embargo remain unchanged.
