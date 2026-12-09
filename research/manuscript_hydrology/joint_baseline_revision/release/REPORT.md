# Joint Baseline revision: sealed supervisor-review archive

`Thesis Joint Baseline Revision.zip` is **19,323,499 bytes**, SHA-256 `bd37e29ee15be3701990ac3b857e92c1eb77e4235d819d337e2fa694afe22d19`. Two deterministic builds matched exactly. The private saved copy was materialized separately and compared byte-for-byte. This is a distinct review candidate, not a formal submission or a delivery to the supervisor.

The archive opens with `READ_FIRST.txt` and places the new **73-page A4 PDF**, editable Word manuscript, source, checklist and offline reading copy under `joint-baseline/`. The new edition adds eight pinned evidence reports across Caldor wildfire, Sandy funding chronology, Whitesburg gauge loss, synthetic peak/lot studies and the human–AI rehearsal. It preserves 507 of the 508 predecessor payloads byte-for-byte, changing only the front guide plus regenerating the checksum manifest. The 70-page edition and original replay files remain intact. The new directory does not replace the frozen Track A artifacts or FY2025 embargo.

## Clean checks

- All 552 payload checksums passed. A separate ZIP auditor checked all paths and hashes and compared inherited bytes. Modifying a geometry input or the completion checklist was rejected even when new staging hashes were supplied. There are 36 exact Git-pinned files in the release overlay.
- Clean extraction regenerated the two updated manuscript sources and the single-file offline reader. The table notebook reproduced all six code cells in an extracted, fresh Jupyter in-process execution and separately with stdlib Python; the executed notebook and stdout matched the stored originals. The predecessor's ten source reconstructions and four scoped notebook streams also replayed. Its two inherited Pandoc warnings concern TeX fallback during the archived checks.
- Chromium verified the reading copy's T27, figures, MathML and tab focus at 1,180, 390 and 320 pixel widths with no external requests or errors. The new table fit inside the viewport at all three sizes. The six inherited offline demos loaded at desktop and phone sizes without remote requests or errors.
- This preserves review software and archived computations. It does not retrain funding models, reacquire geometry, establish decision-time availability or add field validation, signed FEMA funding labels or human-participant evidence.

## Rebuild

Start from the exact [Decision Assurance predecessor archive](https://github.com/leonmarienga/ML-thesis/blob/0c2c2c868099fd7352cf9147c3bc0b0e0d4f82c6/research/manuscript_hydrology/decision_assurance_revision/release/REPORT.md). Stage exact file bytes according to [GIT_PINS.tsv](GIT_PINS.tsv), the [manuscript source](../REPORT.md), the [format proof](../formatted/REPORT.md), and [STAGE_SHA256SUMS](STAGE_SHA256SUMS). Formatted fresh-export metadata can differ; use the exact proof bytes if reproducing the archive hash. `stage.sh` documents the scoped source-to-archive placement. Do not overwrite any predecessor.

```sh
python -I -B package.py "$OLD" stage STAGE_SHA256SUMS "$NEW"
python -I -B audit.py "$OLD" "$NEW"
bash mutate.sh "$OLD"
```

In a clean extraction, run `sha256sum -c SHA256SUMS`, `bash joint-baseline/replay.sh "$PWD" /path/to/fresh-directory` and `python -I -B -S replay-portable.py`. Run the included notebook as documented in its [reproduction report](../notebook/REPORT.md). With Playwright and Chromium, use `node browser.cjs "$PWD"` and the inherited `node decision-assurance/smoke-demos.cjs "$PWD"`; the scripts honor the `CHROMIUM_PATH` and `PLAYWRIGHT_MODULE` variables. The packaged checklist is pinned to the formatted proof checkpoint, and the GitHub checklist has this later seal.
