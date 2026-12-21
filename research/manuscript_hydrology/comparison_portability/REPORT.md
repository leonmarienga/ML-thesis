# Alternate-interpreter acceptance of the sealed 108-page review edition

**Passed:** the exact delivered ZIP reproduced its 17 legacy and 4 add-on results with Linux CPython **3.13.5** and Node **24.24.0**. The original replay receipt used Python 3.12.16. This is an alternate-interpreter check on the same archive, not a new release or a native Jupyter test.

The checker verified ZIP SHA-256 before and after, staged only the 75 members of the two notebook trees into clean temporary directories, and ran the shipped replay with `-I -S -B`. The original case passed; code-cell outputs, the two transcripts and the regenerated add-on notebook matched the archive at the scope of that replay. Node runs the shipped software controls. The 17 legacy outputs were compared separately, not rewritten. No external packages were installed.

Four negative copies independently removed or changed one input. Legacy mutations failed in its input guard: changed bytes were detected by identity, a missing path by the roster check. Add-on mutations failed in its first cell: altered bytes reached the size/hash assertion, while removal failed the path-set assertion. Neither case reached its result cells. The checker itself initially expected a filename in the missing legacy error and failed; it was corrected to match the exact guard, not to relax archive verification. All mutation work used copies, not changes to the sealed ZIP.

```sh
python3.13 -I -S -B research/manuscript_hydrology/comparison_portability/accept.py "/path/to/Thesis Model Comparison and Evidence Review Edition.zip"
```

The sealed package, GitHub Track A and FY2025 embargo are unchanged. This receipt does not verify a live browser, external or in-process Jupyter kernel, full model retraining, field performance or another operating system.
