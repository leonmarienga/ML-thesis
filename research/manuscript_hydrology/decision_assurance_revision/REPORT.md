# Decision Assurance Revision: integrated six-chapter manuscript source

This is a separately versioned working source, not a new delivery, Word/PDF proof or submission. It supersedes the standalone supplement for integration purposes while leaving the sealed 69-page [Evidence Thresholds edition](https://github.com/leonmarienga/ML-thesis/blob/3315530407c3337ee2e1283fd050504f51c89cd3/research/manuscript_hydrology/decision_thresholds_revision/release/REPORT.md) intact. It adds the same-cutoff runoff-bound failure, the signed-accounting boundary, and evidence on human comparison, stock visibility, output provenance and coverage planning to Chapters 3–6. Table T25 has eight rows drawing on nine pinned reports. Each link was fetched at its exact commit. No frozen results change, reserved outcomes are read, model or policy is promoted, or field or participant effect is inferred.

## Exact parent recovered without the recent ZIP

The verified base of the patch is the sealed source SHA-256 `be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910`. Either extract that Markdown from the exact 69-page ZIP or reconstruct it from the [Appendix R source](../transfer_boundary/REPORT.md) (seed SHA-256 `593cfc10dbb56be7e7e419507f0e71cfbed60cfa42008627bfba32bb64b3f036`). Apply the nine rows in [PARENT_CHAIN.tsv](PARENT_CHAIN.tsv), in order, from the research tree pinned at `ee918f6dd5106d6ca4def97308dad70af53e9dee`. At each row check the patch using `git hash-object`, apply with GNU patch `--batch --forward --fuzz=0 -o next.md current.md path/to/patch`, check next.md against the row's SHA-256, and advance it to current.md. All nine stages applied without offsets and produced the exact parent, not the earlier similarly named decision-unit file.

## Rebuild and check

```sh
python -B -I -S build.py parent.md INSERTIONS.md integrated.md
patch --batch --forward --fuzz=0 -o independent.md parent.md DECISION_ASSURANCE.patch
cmp integrated.md independent.md
patch --batch --reverse --fuzz=0 -o original.md integrated.md DECISION_ASSURANCE.patch
cmp parent.md original.md
python -B -I -S verify.py parent.md integrated.md | cmp - CHECK.json
```

The two builds give SHA-256 `08f43bc16b1734476dd3c2e521b140e2fc7e77da169e4b4959a354b35c576b81`. Reversal matched the parent. A changed parent was rejected. Pandoc 3.1.11.1 retained 546 of 548 prior blocks exactly, with explicit changes to the cover label and the table list; all six chapters, 11 source images and 26 source math nodes are preserved. One table and three headings were added. These are source counts, not Word objects or accessibility checks. Clean formatting, offline reader asset and link verification, and release packaging remain separate. The existing review bundle remains the distributed candidate.
