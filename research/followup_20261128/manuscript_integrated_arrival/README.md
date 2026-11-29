# Integrated optional thesis edition: allocation and arrival

The [complete Markdown edition](edition/THESIS_ALLOCATION_ARRIVAL_FOLLOWUP.md) combines the existing six chapters with the physical-provenance, incomplete-request and post-dispatch arrival appendices. Appendix G is linked from the contents, Table T17 is in the table list, and Chapters 3–6 discuss the design, results, limits and conclusion. No model or software was promoted. The fixed supervisor-review package is unchanged. This is not a new Word/PDF release or an institutional submission.

## Rebuild

1. Reconstruct the exact [Appendix F manuscript edition](../manuscript_allocation_annex/README.md) and the exact [Appendix G](../manuscript_arrival_annex/README.md). Only their verified source bytes are needed.
2. Run `python -I -S integrate.py THESIS_ALLOCATION_FOLLOWUP.md APPENDIX_G.md fresh` and compare `fresh/manifest.json` to the version here. This reverses all insertions to verify the earlier manuscript is recoverable byte for byte.
3. Run `python -I -S stage_source.py fresh/THESIS_ALLOCATION_ARRIVAL_FOLLOWUP.md fresh/manifest.json ../allocation_source_stage/source_manifest.json staged` with Pandoc 3.1.11.1. Compare the two staged files against the published manuscript and source check. The stage also resolves an inherited undercount citation to the directory that exists at the pinned historical commit. Independent invocations produced identical outputs; a changed Appendix G was rejected.

The edition includes the same 26 direct, audited Git blobs (including 11 figures). These are pinned in the original [asset manifest](../allocation_source_stage/source_manifest.json); links within companion documents and offsite destinations are not recursively packaged. A later formatted release requires its own document QA and university requirements. Neither conditional simulation estimates actual relief effects, and the work uses no reserved FY2025 outcomes.
