# Evidence Units and Validation: six-chapter source successor

This separately versioned working source integrates six post-seal studies into the full thesis: Methods §3.27, Results §4.27 with Table T29, Discussion §5.20, and a conclusion update. The [75-page Evidence Admissibility package](https://github.com/leonmarienga/ML-thesis/blob/7fa967be3cebc74670b5d225358ea695d129c77c/research/manuscript_hydrology/evidence_admissibility_revision/release/REPORT.md) stays ready for its scheduled supervisor-review handoff to Leon; this revision does not overwrite the package or claim new Word/PDF, notebook, participant, operational or submission readiness.

The three documentary rows test source clocks or accounting scope. The three fictional rows test shared-offset model assumptions, coupling at fixed demand and access marginals, and scenario sampling. The evidence is not pooled. None adds a signed FEMA label, upgrades a decision-time score or promotes a model. The frozen historical 91.01% interpretation and the 143-outcome FY2025 embargo remain unchanged.

## Rebuild and checks

Use the sealed edition's `evidence-admissibility/Manuscript_Source.md` as `PARENT.md`; its SHA-256 is `620488c272bbe25f9cf310612290e9e274d544fa4fa8d9d1e0160d48627b2e52`. The build refuses another parent and reverses its edits to confirm exact recovery. Rebuild with:

```sh
python -I build.py PARENT.md EDITION.md
pandoc -f markdown -t json PARENT.md > parent.json
pandoc -f markdown -t json EDITION.md > edition.json
python -I verify.py EVIDENCE_DIR parent.json edition.json
bash preview.sh EDITION.md INTEGRATED_ARRIVAL_ASSETS_DIR review.html
```

In `EVIDENCE_DIR`, place the exact six repository objects as named in [EVIDENCE.tsv](EVIDENCE.tsv) (all present under commit `6c29f045a19acaea22d52fedee1593dd168dd4a4`). In the sealed ZIP the inherited assets directory is `evidence/research/followup_20261128/manuscript_integrated_arrival/edition`; use the entire figures subtree. Evidence is hash-checked before reading. [Proof](PROOF.json) records 597 unchanged inherited blocks plus one changed edition line, all six chapters, 11 unchanged figures, and ten added blocks; six new links and six quantitative rows checked against their exact evidence. Perturbed source and evidence were both refused. This check does not rerun the six archived experiments.

Two sources and two HTML builds matched byte-for-byte with Pandoc 3.1.11.1. Source SHA-256: `eedf2d4569f060f72f4b9471955854ab1d033b340b92d06b6ac3e87c672e9600`. Offline HTML SHA-256: `6ad42a0a3bb681d1ce127670fe0d9fef7d41869c47d1541bf8111ddbd6d77f99`. [Offline browser receipt](BROWSER.jsonl): all 11 figures present, no external requests or page errors; the complete six-row T29 fit within both checked widths (1180 and 390 px). `node browser.cjs review.html` accepts `CHROMIUM_BIN` and `PLAYWRIGHT_REQUIRE` selectors for a local Chromium executable and Playwright module, respectively. The Markdown and HTML are rebuilt from the exact base and reviewed insertions rather than keeping a second large full source copy. Next presentation step, if needed for a newer package, is separate Word/PDF rendering and clean notebook/release verification.
