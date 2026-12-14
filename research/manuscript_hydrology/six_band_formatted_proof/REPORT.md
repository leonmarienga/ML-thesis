# Six-band analysis revision: staged native manuscript proof

This formatting checkpoint takes the separately versioned T42 source and adds its 18 insertion runs to a copy of the sealed T33 Word proof. It does not change the sealed supervisor-review package, rerun a model, add FY2025 labels, or constitute an institutional submission.

The formatter retains all six chapter anchors and all inherited body content apart from two presentation-only cover paragraphs. It adds a T42 entry to the list of tables, preserves figure objects and native equations, and copies new external links into the native Word relationship file. Table T42 reports 308/376 historical band matches and 2/13 exact bands for declarations at or above $50M; neither number measures decision-time forecast skill. The eventual mission predictors are retrospective.

## Reproduce

Use the exact T33 Word and Markdown from the [sealed T33 package](../record_range_revision/release/REPORT.md) (the T33 proof files; identify by digest), and the [integrated T42 source](../six_band_defense_revision/REPORT.md). All three input digests are enforced before the builder reads their content. Use Pandoc 3.1.11.1, the bundled runtime Python containing lxml and PyMuPDF, and LibreOfficeDev Writer 26.8.0.0.alpha0 (2c87e51). Then run:

```sh
bash build.sh exact-T33.docx exact-T33.md exact-T42.md fresh-proof-dir
```

The verifier compares both Word outputs byte-for-byte; it checks parent XML preservation, chapter and exhibit counts, and all PDF pages by text, pixels, outlines and link geometry. PDF container hashes may vary across runs. [FORMAT.json](FORMAT.json) records the tested files. An all-page reading-scale layout and navigation review, then full software/notebook package assembly, remain separate gates. No new release or delivery is implied by this checkpoint.
