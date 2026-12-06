# Integrate the Nashville and Stawamus evidence in Chapters 3–5

This source-only revision adds four paragraphs to three existing sections. §3.20 documents the fixed-calendar Nashville design and the separate observation-identity check. §4.20 contrasts a selected March 2021 sampled crossing with a same-site January–March 2022 quarter of no sampled 40-ft exceedances, then reports the Stawamus clock conversion and unresolved discharge mismatch. §5.13 explains why neither example supplies a warning-performance or field-effectiveness estimate. Four pinned links point directly to the underlying reports. The distinction between advisory and warning, issue and receipt, and stage and discharge is explicit.

The selected Nashville case is not independent validation. The fixed quarter has 22 missing samples and only one advisory episode; zero sampled exceedances is not proof of continuous non-exceedance. The Stawamus comparison is not a forecast score. This revision did not acquire more held data, change any experiment, retrain a model, open FY2025 outcomes, change Track A, or replace the delivered 64-page release.

## Reproduce the source only

Rebuild the [exact Chapter 6 synthesis source](https://github.com/leonmarienga/ML-thesis/blob/8f822401cf249e9fc6845e53694b630df9ec841b/research/manuscript_hydrology/timing_reserve_revision/synthesis/REPORT.md) as `parent.md` (SHA-256 `7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a`). From this directory, with Python, GNU patch and Pandoc:

```sh
sha256sum -c SHA256SUMS
python -B -I -S build.py parent.md revised.md
patch --batch --fuzz=0 -o via_patch.md parent.md CLOCK_CONTROLS.patch
cmp revised.md via_patch.md
python -B -I -S verify.py parent.md revised.md | cmp - CHECK.json
```

Both paths produced SHA-256 `46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056` in a clean directory; a one-byte parent mutation was rejected. The independent verifier removes only the inserted text, recovers every parent byte, and checks that the other 498 parsed blocks (including math and references) are unchanged. The HTML structural check preserves 33 tables and 11 images. The default Pandoc HTML check emits the same inherited TeX fallback warning for Appendix L's coverage formula in both versions; it is not the final math rendering pipeline. Word, PDF, math and packaged offline-reader QA for this new source remain open.
