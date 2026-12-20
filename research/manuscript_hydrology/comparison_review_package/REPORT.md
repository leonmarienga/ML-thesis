# Model Comparison and Evidence Review Edition

**Built, extracted, replay-tested and privately saved.** The new 108-page PDF, editable Word, Markdown and 71 page locators agree with the [layout-reviewed pair](https://github.com/leonmarienga/ML-thesis/blob/e0f0c0247660c56b8c86867b26c8648b9f295c80/research/manuscript_hydrology/comparison_release_layout/REPORT.md). The standalone ZIP includes the four prior offline demos and their unmodified evidence, a separately labeled aggregate funding comparison preview, the original 17-cell evidence notebook, and the new four-cell supplement. The new preview has logic tests, not current real-browser acceptance; no site was published.

Two builds yielded the same 6,312,045-byte ZIP, SHA-256 `76acd2c509dd42b11d1e9090a21aad1c8cba5f6123769b369caa180a32d8c4b6`. An independent extraction verified CRC and 130 file hashes, all 17 landing-page link targets, all 71 reader-link page fragments and both transcript replays. The stored private copy read back byte-for-byte. The original archive was not overwritten. No external recipient or formal submission; private chat delivery is separate.

## Reproduction

Use the exact prior 104-page review ZIP, the staged native files and current reader map from the [layout checkpoint](https://github.com/leonmarienga/ML-thesis/blob/e0f0c0247660c56b8c86867b26c8648b9f295c80/research/manuscript_hydrology/comparison_release_layout/REPORT.md), the [offline supplement](https://github.com/leonmarienga/ML-thesis/blob/5fc4c8dc24b54931e9c2f83e0ca0542d23737837/research/manuscript_hydrology/comparison_evidence_notebook/REPORT.md) with its 11 input objects, and the [viewer and fictional import example](https://github.com/leonmarienga/ML-thesis/tree/51bc3fae1b989899881876c25df6e989a51d1d48/research/software/comparison_viewer).

```sh
python3 -I -B build_comparison_zip.py OLD_ZIP NATIVE_DIR SUPPLEMENT_DIR VIEWER_DIR OUTPUT_ZIP
python3 -I -B verify_comparison_zip.py OUTPUT_ZIP
```

The clean readback replays notebook logic in standard Python and Node (not a new Jupyter-kernel run), requires no further data downloads, and verifies static landing references without newly launching a browser. It does not certify full retraining, human participation or field effectiveness. Frozen Track A and all FY2025 reserved outcomes remain protected.
