# Clean, sparse-input retraining of the historical target-blind router

The [original target-blind six-band experiment](https://github.com/leonmarienga/ML-thesis/blob/c64450566330994c31e90ff287ed72e43187badc/research/followup_20261128/target_blind_router_v1/RESULTS.md) already had a scientific disposition: do not promote it. This check closes a reproducibility gap for that specific classifier. It refits its baseline and candidate models from the exact FY2010–24 input in newly created virtual environments installed only from 11 SHA-256-pinned local wheels. No existing model objects are loaded. It uses the original chronological split, episode purge, fitting, held-outcome stress tests, prediction serialization and scoring functions without changes.

The sparse runner checks the exact original Git blob and SHA-256 of the single historical input, plus the original model source, protocol and archived receipt, instead of requiring a full checkout at the frozen commit. This is a separate custody mechanism; it is not a claim that the original checkout guard was executed. The raw cohort is not duplicated in this folder. The code verifies the source digest before using the table and the original program checks fiscal-year bounds before loading the band labels. Frozen Track A predictions and the FY2025 records are not used.

**Result:** the sealed held prediction table matches the archived SHA-256 exactly (`98a4f73981cf1818c7aac30a32c3ab68b44de62a31a342ef192fd88d9b3a06fd`). All summary fields match except the Python patch version (3.12.16 rather than 3.12.14). All six held-target perturbation checks pass and the promotion gate remains false. The first attempt failed before importing the model because the new harness had a mistyped checksum; that literal was corrected to the archived value without relaxing the guard. A deliberate one-byte change to the historical input was then rejected before creation of the output directory.

## Reproduce

Start with CPython 3.12, pip with its `--python` option, the locally available wheels matching `WHEELS.sha256` and only the exact [historical cohort file](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/results/hazards/cohort_features.csv). Expected cohort Git blob: `1274fa8381abc34032b55bba4d78e71999f515a9`. Do not download the FY2025 roster.

```sh
bash run.sh /path/to/wheel-cache /path/to/cohort_features.csv fresh
(cd fresh/results; sha256sum -c /absolute/path/to/OUTPUTS.sha256)
```

Byte-level output hashes are scoped to the tested Linux x86-64 environment and Python patch version. The wheel cache is not bundled; the script verifies rather than downloads it. This is full refitting of the two named historical classifiers only, not a cold reconstruction of the original evidence-acquisition pipeline, full dollar-model retraining, a reopened nested-router parity gate or genuinely independent funding validation. No improvement was claimed.

Both independently installed environments produced byte-identical files for all ten outputs.
