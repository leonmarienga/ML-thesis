# Evidence Units and Validation: sealed supervisor-review package

The 10 December 2026 six-chapter edition is available as one portable supervisor-review ZIP. It includes the 77-page A4 PDF and matching editable Word, the offline manuscript and six offline demos, completed T29 notebooks, pinned nine-file T29 inputs, and the inherited review package. The earlier archive is unchanged. The root checklist in the ZIP is the pinned pre-seal snapshot; this receipt and the repository root checklist record the release outcome.

| Release identity | Value |
| --- | --- |
| File | Thesis Evidence Units and Validation.zip |
| Bytes | 32,311,667 |
| SHA-256 | `a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2` |
| Library file and version | `libfile_568af0d5b28c819190396351bdd2edb2`, version 0 |
| Pinned source, native render and notebook scope | `a727e6d36b070a15a9e83c313c4cc2997bdce6c8` |
| Exact 75-page predecessor SHA-256 | `0121ef26bf78d63d9ead365437fdc3e907ace5a3794a6df8c0cddfe2298a5fed` |

Two deterministic builds agreed byte for byte. The exact archive was read back independently from Library and matched its original local bytes and version. The ZIP verifies 656 payload checksums and 40 Git object pins beyond the inherited payload. 605 prior paths remain byte-identical at their original locations. Three prior root indexes are retained under `evidence-units/parent/` while updated counterparts sit in the archive root. One altered PAGER input was refused before the ZIP was written.

## Clean-extraction checks

- Verified the checksums in a new extraction, rebuilt the full manuscript and offline HTML through the inherited evidence-admissibility replay, and matched both current artifacts exactly. [Replay output](REPLAY.log) includes T29 and the inherited scope.
- Rebuilt T29 and executed all seven Jupyter cells against the bundled inputs in the pinned environment. The executed archive notebook and transcript matched byte for byte.
- The offline manuscript passed at 1180 and 390 px with 11 figures, all six T29 rows, no remote requests and no page errors. All six demos passed at both widths. See [reader check](BROWSER.jsonl) and [demo checks](DEMOS.json).
- The separate [native review proof](../formatted/REPORT.md) preserves 40 editable tables, 11 figures and 147 native math objects. All six report links for T29 are on page 41.

## Open or replay

Extract the entire ZIP and read its `READ_FIRST.txt`. Open `evidence-units/Thesis_Evidence_Units_and_Validation.pdf` or its DOCX companion. Run the scoped clean replay from the extracted root:

```sh
sha256sum -c SHA256SUMS
bash evidence-units/replay.sh "$PWD" /path/to/new-empty-directory
```

The build recipe is [assemble.py](assemble.py); it requires the exact predecessor, an overlay of the documented current files, and [GIT_PINS.tsv](GIT_PINS.tsv). Assemble with `python -I -B assemble.py predecessor.zip overlay GIT_PINS.tsv successor.zip`. The function checks input hashes before assembling and refuses to replace an existing target. The released binary does not require network access for the reader, demos or standard-library replay. The documented replay uses Pandoc for manuscript regeneration; the in-process Jupyter rerun uses the separately pinned dependencies. Neither is a fresh fit of all historical models.

This package adds three documentary checks and three synthetic studies, not operational verification, new authentic signed obligations, a promoted model, or a human-participant study. No reserved outcomes were used. This is for supervisor review only; formal university submission and any participant work are separate.
