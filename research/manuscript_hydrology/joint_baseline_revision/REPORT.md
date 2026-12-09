# Joint Baseline manuscript source revision

**Status:** integrated, built twice, and structurally verified, with a single-file offline HTML preview. This source branch is separate from the 70-page Decision Assurance review ZIP. No new formatted Word or PDF, supervisor delivery, university filing, participant study, or prospective performance is claimed.

The verified Decision Record parent is defined by SHA-256 `21bdd5fbc4382b787ae9c3d9125e263bf72eace02781de0f5192bbea713cffc0` ([exact reconstruction recipe](https://github.com/leonmarienga/ML-thesis/blob/1b2f7b0f8a86d176c7308e3d9fdfeb13cdb79c2e/research/manuscript_hydrology/decision_record_revision/REPORT.md)). This patch adds sections 3.25, 4.25, table T27, discussion 5.18 and a Chapter 6 conclusion paragraph. The table pins the four supporting reports: Caldor bulletin naming, Caldor infrared persistence, exact three-zone lot routing, and randomized-design rehearsal under advice carryover. The physical and fictional evidence and claims remain separate. The manuscript links to the exact FireBench data DOI.

- Source SHA-256 `ad12139cc133b0144602e94232cf995be41ad9f31ab465c331037d9e18a01dc3`.
- The AST comparison confirms 569 inherited blocks are identical in the parsed manuscript (only the original version-line block changes), 12 additional blocks, all six chapters and 11 figures, 37→38 tables, 27→32 Markdown formula nodes, and five exact new resource links. A modified parent is rejected. 91.01% remains retrospective and all 143 FY2025 reserved outcomes remain embargoed.
- Pandoc 3.1.11.1 single-file preview SHA-256 `2f6382e5be7f0e8864761e4c655e263789768a08f5bbe94affbd25a11bdb15fa`, 1,189,115 bytes. Two clean renders match exactly. The HTML contains 9 inline SVGs, 2 PNG data URLs, 38 tables, and 35 MathML nodes (including inherited conversion expansion). The preview check requires no external render assets or active script references. It does not replace a PDF pagination or browser usability review.

## Rebuild

Supply exact Decision Record parent Markdown and the `research/followup_20261128/manuscript_integrated_arrival/edition` directory from the pinned Decision Assurance evidence archive. The HTML preview is generated, not stored in Git.

```sh
python -I -B build.py /path/to/decision-record.md joint-baseline.md
pandoc -f markdown -t json /path/to/decision-record.md > old.json
pandoc -f markdown -t json joint-baseline.md > new.json
python -I -B verify.py old.json new.json
bash preview.sh joint-baseline.md /path/to/edition joint-baseline.html
```

The fixed prior review archive, model files, funding outcomes, prototype and ethics conditions are unchanged. Next packaging steps are a separate Word/PDF proof and an eventual clean evidence/reproduction ZIP once a material edition is worth replacing for review.
