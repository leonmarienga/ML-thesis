# Clean-wheel replay acceptance for the 47-page review archive

**Result: all three bundled notebooks passed on a clean alternate interpreter.** This check used the exact 47-page Thesis Process and Implementation Revision ZIP, SHA-256 `0b1093a320e09a95c6683edee856c4ec2518e7773a909cce9fa5c92e0c65e10d`. The edition and reader package are unchanged.

## Method

- Verify the immutable ZIP digest, all **108** hashed file entries (109 total files), and **17** nested Appendix L input checksums. Extract only replay paths into temporary storage. Verify the original archive digest again at the end.
- Use **Linux x86_64, CPython 3.13.5** from `/usr/bin/python3.13` and **uv 0.13.9** to create two new unseeded, non-system virtual environments. Install the exact supplied dependencies with cache disabled and `--only-binary :all:`: **37** wheels for Thesis Archive and Appendix L (their normalized pins match); **38** wheels for Appendix M (same plus NumPy 2.3.5). No packages or wheels were copied from previous environments. Both dependency checks and inventory comparisons passed. The constraints filenames say Python 3.12 because that was the original environment; dependency pins were **not** edited for this 3.13.5 check.
- Run the three shipped CLI entry points separately in fresh Python processes via their in-process Jupyter kernels, with no server or separately transported kernel. Compare cell sources, IDs, execution counts, and stdout streams against the bundled references, separately from notebook metadata and file equality. The regenerated files also matched byte-for-byte, including metadata.

| Notebook | Code cells passed | Executed file SHA-256 (reference and clean run) |
| --- | ---: | --- |
| Thesis archived reproduction | 4 | `b453eafe1aa68fa370ac3c77ea257a6c4d4479f6e5911a19def1930a6bf388ed` |
| Appendix L | 4 | `d81765069568d71ef2af4da046aadf167f90009e93cd99b0d48ab0479e22d96e` |
| Appendix M | 4 | `b9f456721b53f876921ddf0212e66bb14585a3d4a110ffe93590c2f2a3329665` |

## Independent arithmetic checks

A separate standard-library checker matched the replay/reference link and reaggregated selected evidence without calling the notebook verifiers. It recovered all five archived funding MAEs to the cent from **1,880** predictions on FY2019–24 rows, the six Napa timestamps and the **576** synthetic road-grid slots. It independently recounted the six Florence cutoff comparisons (receipt clock unverified), verified the larger feasible allocation's 5/12 minimum and stock-bound maximum of 42 delivered units, and recovered six policy summaries from **288** fictional world scores. For Appendix M, it reconciled three Desmond held-event MAEs from **1,080** archived day/model rows, counted **12,288** fictional transfer rows and **400** constraint rows, and checked the Salima reported target of 1,000 households, zero cash achieved, and CHF 2,742.20 difference between narrative spend and visible categories. This is an independent reaggregation of selected outputs, not independent validation of the underlying datasets or physical mechanisms.

## Reproduce

    flock -n ../../.research-continuation.lock python -I -S -B run_portable.py "/path/to/Thesis Process and Implementation Revision.zip" > fresh-replay.json
    python -I -S -B check_outputs.py "/path/to/Thesis Process and Implementation Revision.zip" fresh-replay.json > fresh-crosscheck.json
    sha256sum -c SHA256SUMS

Use the advisory lock in the shared research workspace; omit the workspace-specific lock elsewhere. Wheel installation needs network access to the public package index. Notebook calculations use staged local evidence and require no new data acquisition. The initial default-cache bootstrap was blocked by a read-only home directory; a task-local temporary home and disabled cache resolved it with no permission change. The preserved artifacts contain only source and aggregate receipts, not raw package payloads, wheels, environments or regenerated notebooks.

**Limits:** One alternate Python version on one Linux host, not Windows, macOS, another CPU or a general portability guarantee. This is not full historical retraining, external dataset validation, forward forecast effectiveness, a human-participant result, or institutional submission. Desmond's diagnostic refit still uses post-anchor observed rainfall. Salima remains documentary arithmetic (no raw trigger replay). No protected FY2025 outcome was accessed.
