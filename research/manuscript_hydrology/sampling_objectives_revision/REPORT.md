# Integrated manuscript source: native sampling and allocation objectives

This is a complete six-chapter source update to the [Warning Clock and Gauge Evidence edition](https://github.com/leonmarienga/ML-thesis/blob/7374fb95b311f2533a6c619c8268fc053490dd00/research/manuscript_hydrology/clock_control_revision/release/REPORT.md). Nine paragraphs were inserted across Chapters 3–6, with five pinned evidence links. They integrate the earlier Cedar Rapids and fictional allocation addendum, the subsequent Skagit sampled control after warning-archive recovery, and the qualified-peak versus surveyed-elevation comparison.

The stage results report native and grid observations separately; the warning roster is not dissemination or independent forecast validation. The qualified USGS peak is not substituted into the admitted series. The fictional policy result differentiates the lower bound for the missing-request group from the overall guarantee across all requests. No funding-model or human-effect result was changed.

The independently verified source retains all 502 prior Pandoc blocks verbatim, including 133 headings, 33 tables, 11 image blocks and 26 parsed math objects. It also keeps the references and recovers every byte of the parent by removing only the inserted text. These are source counts, not rendered objects or accessibility checks. Numeric anchors were checked against the pinned [evidence receipts](SOURCES.tsv). No research experiments were rerun, and no formal submission occurred.

## Rebuild

Use exact Manuscript_Source.md from the sealed Warning Clock and Gauge Evidence archive at 7374fb9 (SHA-256 of the archive: cf7507548b7b7db49fd527b1aa9bbbfb3dc4f24cb7d026e7ef8a82c143a24541; source hash in CHECK.json). It is not overwritten. In a clean work directory with Python, GNU patch and Pandoc:

```sh
sha256sum -c SHA256SUMS
python -I -S -B build.py parent.md revised.md INSERTIONS.md
patch --batch --fuzz=0 -o independent.md parent.md SAMPLING_OBJECTIVES.patch
cmp revised.md independent.md
python -I -S -B verify.py parent.md revised.md INSERTIONS.md | cmp - CHECK.json
```

An edited parent is rejected. The previously sealed Word, PDF, offline demonstrations and notebooks remain unchanged and usable for supervisor review. The source update is ready for its own formatted proof, not yet approved for handoff or filing. Track A and the FY2025 embargo remain untouched.
