# Reference sensitivity and durable review: six-chapter source and offline reader

**Integrated, independently rebuilt and browser-checked; Word/PDF proof and portable archive are separate.** This successor keeps the already delivered [65-page review edition](https://github.com/leonmarienga/ML-thesis/blob/0d9deca17994908da5f4f384ef6368760772ffe1/research/manuscript_hydrology/sampling_objectives_revision/release/REPORT.md) unchanged. It adds three sections in Chapters 3–5, a concise conclusion and claim-tracing update, three verified primary reference entries, and one four-row results table. There are no new scored model comparisons.

- **Ahero:** the common-support archive comparison preserves the opposite changes in absolute difference against SAT and RNL, whose daily partitions share a pentad total. One retrospectively selected episode cannot confirm skill; the original availability screen leaves all four exact forecast fields unverified for decision use.
- **Funding:** 23 published quantities are screened as 23 rows (not independent episodes). The GAO audit distinguishes authority, obligations and payments even when two quantities share a numeral. It admits zero signed declaration-level outcomes and does not change the fixed specialist.
- **Review:** the dated prose separates transactional recovery, the in-process WSGI request tests and local Chromium interaction. Replayed fictional outcomes are not evidence of authenticated production behavior or of a human effect.

## Exact replay
The exact parent is `Manuscript_Source.md` from the sealed Gauge Sampling and Allocation Objectives ZIP, SHA-256 `6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe`. Stage it as `parent.md`. Stage the six exact receipts listed in [SOURCES.tsv](SOURCES.tsv) under `evidence/`, named by the first column. They are read only to check published claims; no raw research datasets or full model training are required.

```sh
sha256sum -c SHA256SUMS
python -B -I -S build.py parent.md INSERTIONS.md revised.md
patch --batch --fuzz=0 -o independent.md parent.md FIXTURE_RECEIPTS.patch
cmp revised.md independent.md
python -B -I -S verify.py parent.md revised.md INSERTIONS.md SOURCES.tsv evidence | cmp - CHECK.json
```

Removing the eight additions restores the parent byte-for-byte; all 511 earlier Pandoc blocks remain in order. The independent verifier counts the 3 new headings, 15 paragraphs (including bibliography and table caption), and 1 table; checks the six pinned receipts; and preserves figures and equations. A changed parent failed closed in a clean replay.

For the illustrated offline reader, reconstruct the exact [prior reader-builder](../sampling_objectives_revision/reader/REPORT.md), then run `python -B -I -S adapt_reader.py OLD_BUILDER.py reader.py`. Run `python -B -I -S reader.py revised.md PRIOR_EVIDENCE_DIR PRIOR_RESOURCES.json reading-copy.html` using the prior ZIP's evidence directory and reader-build/resources.json. Two independent invocations yielded the same bytes (see [READER.json](READER.json)). The build interpolates no evidence and pins only existing relative links. Use the prior pinned Chromium and `node check_reader.cjs /absolute/path/to/reading-copy.html`: the [browser receipt](BROWSER.json) checks the new table; 11 figures, 34 tables, 132 MathML nodes and 32 resolved internal links remained usable at 1180, 390 and 320 px. No attempted network requests, script errors or horizontal page overflow in that check. The offline reader's navigation and layout are separate from the RQ5 fixture.

Word, 65-page parent PDF, notebooks, Track A and all 143 reserved FY2025 outcomes were unchanged. This source/reader candidate is not a new handoff, a submission or a participant study.
