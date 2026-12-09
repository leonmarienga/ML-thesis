# Evidence Admissibility: sealed 75-page supervisor-review archive

**Thesis Evidence Admissibility Revision.zip**, 25,796,518 bytes, SHA-256 `0121ef26bf78d63d9ead365437fdc3e907ace5a3794a6df8c0cddfe2298a5fed`. Two deterministic writes matched; a separately materialized private saved copy also matched exactly. This is a new review candidate, not a delivery to the supervisor or a formal submission.

Open `READ_FIRST.txt`, then the **75-page A4 PDF** or editable Word in `evidence-admissibility/`, with the offline reader, exact Markdown source, checklist, and a replay script. The 73-page Joint Baseline and 70-page Decision Assurance editions and their existing demonstrations and replay files are preserved. The new evidence is scoped to the Dadia 2022 map edition and source-link audit, the fictional wildfire observation test and Irma accounting scope.

## Verification

- All 607 payload SHA-256 checksums and ZIP CRCs passed on clean extraction. Independent intake verified 55 new members, 551 predecessor payloads byte-identical and only the root guide replaced (the checksum manifest is regenerated). The overlay has 47 exact Git-pinned files checked against the notebook-stage Git tree. Changing Dadia evidence and recomputing its staging checksum still failed the Git-pinned gate.
- Clean extraction reconstructed three successive Markdown sources, the latest embedded HTML and both T27/T28 notebook sources with exact transcript checks. The archived T28 also ran in a fresh Jupyter in-process kernel and matched the executed notebook byte-for-byte. The predecessor portable replay succeeded with two inherited TeX fallback warnings. No new raw satellite/government document downloads are required for the bundled replays; original publisher PDFs, vectors and web HTML were not added.
- All six preserved demos ran on desktop and phone widths offline, and the latest reading copy passed 1,180/390/320-pixel browser checks, including size and tab navigation between evidence links. No external requests or page errors. The verified 75-page Word/PDF proof from the separate format run was staged by exact identity; this packaging run did not render it again.
- This package reproduces archived and fictional evidence, not full funding-model retraining, a field evaluation, a participant study, original decision-time receipt, or a new signed FEMA target. Frozen Track A and the FY2025 embargo are unchanged.

## Build and verify

Use the exact [Joint Baseline predecessor](https://github.com/leonmarienga/ML-thesis/blob/6c043626e1e1694444e497e13160323a0606b63d/research/manuscript_hydrology/joint_baseline_revision/release/REPORT.md). Stage exact source receipts and proof artifacts using [GIT_PINS.tsv](GIT_PINS.tsv) and [STAGE_SHA256SUMS](STAGE_SHA256SUMS). Input source, format and [notebook](../notebook/REPORT.md) are separate versioned steps. The packaged checklist is pinned to the notebook checkpoint rather than this later seal. Use exact proof bytes to recreate the archive identity; Word/PDF metadata can vary on fresh renders.

```sh
bash stage.sh "$ASSETS_AND_RECONSTRUCTED_WORK" stage
python -I -B package.py "$OLD" stage STAGE_SHA256SUMS "$NEW"
python -I -B audit.py "$OLD" "$NEW"
```

From a clean extraction, run `sha256sum -c SHA256SUMS`, `bash evidence-admissibility/replay.sh "$PWD" /path/to/new-directory`, `python -I -B -S replay-portable.py`, and the bundled T28 notebook replay against `evidence/`. The checks `node browser.cjs "$PWD"` and `node decision-assurance/smoke-demos.cjs "$PWD"` accept the existing `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` variables.
