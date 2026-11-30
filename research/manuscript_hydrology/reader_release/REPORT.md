# Clean reader-side rehearsal of the delivered review ZIP

**Result.** The exact 5,428,984-byte Hydrology and Logistics Review Edition, archive SHA-256 `3504b1506ae8bfef785760d09642b78c6d18f25be8cffb1336f35b2e9417c73a`, passed from fresh scratch directories with spaces in their names. Verified all seven members against the archive identity and six internal manifest entries. Poppler opened the 38-page A4 PDF, and the DOCX parsed with 19 native tables and 106 genuine Word math elements. This checks packaged artifacts, not renderer equivalence or institutional compliance.

**Standalone versus replay.** The viewer works from the extracted ZIP without a checkout: a fresh offline Chromium session exercised 24 I-40 fixture rows at each of two viewport sizes, keyboard and source-panel controls, unchanged baseline panel metrics, no overflow and zero page errors or HTTP requests ([browser receipt](browser.json)). The ZIP does not contain the notebook's research dependencies. For replay we copied only the 56 pinned evidence files plus the verifier and catalog into a separate temporary directory. All six unchanged code cells in the actual delivered notebook produced byte-identical stdout in isolated CPython 3.12.14. This is a Python replay of the code cells, not a Jupyter server or a training run. It checks the archived funding calculations, not every new hydrology or logistics claim. A one-byte ZIP change, missing evidence, and change to a ledger each failed ([negative receipt](negative.json)).

## Verify an author-supplied copy

Run under Python 3.12 with Poppler's `pdfinfo` on PATH:

```bash
python -I -S verify_reader_release.py "/path/to/Thesis Hydrology and Logistics Review Edition.zip"
python -I -S verify_reader_release.py "/path/to/Thesis Hydrology and Logistics Review Edition.zip" \
   --evidence-root "/path/to/exact/read-only funding evidence"
```

The first command works without a thesis checkout ([structure receipt](core.json)); the second replays the notebook ([full receipt](full.json)). The 56 evidence paths and hashes are in the funding artifact catalog at scientific commit `70251840d013e727eade37baab91e3709b714928`. Stage only those case-safe paths, preserving their repository-relative names. The two bootstrap files, `research/funding_rl/verify_funding_edition.py` and `research/funding_rl/funding_review_artifact_sha256.json`, are available at the [formatted review checkpoint](https://github.com/leonmarienga/ML-thesis/tree/6b182cffe2794aa43b0dd32777aa805cd7e61c93/research/funding_rl). The runner refuses drift instead of silently following a moving branch. A full checkout is not required. The exact earlier browser check can be repeated against the extracted viewer using the [I-40 test project](https://github.com/leonmarienga/ML-thesis/tree/096523682dab03922ce23949278ed3280d140b1e/research/prototype_i40) and the recorded Chromium binary. External source links were not opened during the no-network viewer test.

The reviewer package remains unchanged. No FY2025 outcomes, participant records, or new model fitting were involved. EUL submission checks and clean end-to-end model reconstruction are still open.
