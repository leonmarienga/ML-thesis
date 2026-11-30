# Batch 11 focused numerical replay: NumPy CPU dispatch

## Finding

The previously discrepant frozen Batch 11 `coverage_specialists/inner_selection.csv` now reproduces **byte for byte** locally when the existing CI NumPy CPU-feature mask is applied. With the mask off, the discrepancy returns at the same magnitude as the earlier local report. A 2×2 contrast isolated the mask as the relevant setting on this Linux x86-64 host; changing only the OpenBLAS core target did not fix it. The exact relationship under different processors or builds, and the individual NumPy kernel responsible, were not tested.

The source and all accessed historical input and reference files were verified against their Git blob hashes from frozen commit `b0b6edb229d112dd6d11896a512bf1112414e4f6`. There was no change to source models, archive bytes or the CI comparator (`rtol=1e-7, atol=1e-7`). This is a focused rerun of the one discrepant table, not a new full Batch 11 CI replay or a new funding-validation study. Other Batch 11 tables were verified in the [earlier independent run](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/replay/CONTINUOUS_BATCHES_11_14.md). Batch 5 remains open. No FY2025 outcomes were accessed.

| Case | OpenBLAS actually loaded | NumPy mask | Unchanged CI comparator | Outside tolerance: inner MAE / inner tail MAE |
|---|---|---|---|---:|
| Host default | SkylakeX | Off | Fail | 6 / 6 |
| BLAS-only override | Haswell | Off | Fail | 6 / 6 |
| NumPy mask only | SkylakeX | On | Pass, byte-identical | 0 / 0 |
| Original workflow settings, two processes | Haswell | On | Both pass, byte-identical | 0 / 0 |
| Additional BLAS target | Nehalem | On | Pass, byte-identical | 0 / 0 |

All 26 decision rows, including eligibility flags, were unchanged under all settings. The 12 failures were confined to the retrospective eventual-obligation proxy's positive-amount hurdle arm; neither reference column changed. Max differences were $99.35853236 and $2,072.66502368. With the mask off, the two results were themselves byte-identical. See [comparison](COMPARISON.json) and [numeric build fingerprints](NUMERIC_BUILD_HASHES.tsv). On and off table SHA-256 values start `ae8f01ef` and `e7bb6d92`, respectively. This does not address the separate FY2022 archived-router probability gate.

## Reproduce

Copy `audit_inner.py`, `compare_inner.py`, and `INPUT_GIT_BLOBS.txt` into an empty scratch folder. In a local thesis clone, apply the following to export exactly the named FY2010–24 inputs and analysis modules without switching or writing to the frozen branch. Set `scratch` to the absolute scratch folder path before running:

```bash
set -euo pipefail
frozen=b0b6edb229d112dd6d11896a512bf1112414e4f6
mapfile -t paths < <(awk '$2 !~ /^reference\// {print $2}' "$scratch/INPUT_GIT_BLOBS.txt")
git archive "$frozen" "${paths[@]}" | tar -x -C "$scratch"
mkdir -p "$scratch/reference"
git show "$frozen:research/continuous/coverage_specialists/results/inner_selection.csv" \
  > "$scratch/reference/inner_selection.csv"
cd "$scratch"
while read -r expected file; do test "$(git hash-object "$file")" = "$expected"; done < INPUT_GIT_BLOBS.txt
```

Tested with CPython 3.12.14, NumPy 2.5.5, SciPy 1.18.1, pandas 2.3.3, scikit-learn 1.9.1, joblib 1.6.0, threadpoolctl 3.7.0 (metadata readout only, not the 3.8.0 recorded by original CI). Individual process logs record both loaded BLAS libraries. In a numerical environment with these versions:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mask=X86_V4,AVX512_ICL,AVX512_SPR
env -u OPENBLAS_CORETYPE -u NPY_DISABLE_CPU_FEATURES python audit_inner.py host_default --literal-geospatial-constants
env -u NPY_DISABLE_CPU_FEATURES OPENBLAS_CORETYPE=Haswell python audit_inner.py blas_only --literal-geospatial-constants
env -u OPENBLAS_CORETYPE NPY_DISABLE_CPU_FEATURES="$mask" python audit_inner.py numpy_only --literal-geospatial-constants
OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="$mask" python audit_inner.py pinned --literal-geospatial-constants
OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="$mask" python audit_inner.py pinned_repeat --literal-geospatial-constants
OPENBLAS_CORETYPE=Nehalem NPY_DISABLE_CPU_FEATURES="$mask" python audit_inner.py alternative --literal-geospatial-constants
python compare_inner.py pinned pinned_repeat alternative host_default blas_only numpy_only
```

The diagnostic imports the original `archive`, `get_split` and `choose` functions. Its compatibility switch reads five independent literal constants directly from the hashed geospatial module without running unused geospatial imports; no geospatial features are rebuilt and the estimator graph is unchanged. With full pinned geospatial dependencies installed the switch may be omitted; that additional environment was not exercised here. There is no rerun of external sources, outer estimation or already-passing service, coast, or logistics batches.
