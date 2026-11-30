# Batch 5 targeted ablation reproducibility with the original CPU mask

The four archived output CSV payloads from the previously discrepant geography ablation are **byte-identical** when run with the frozen workflow's NumPy CPU-feature mask on the tested Linux x86-64 host. With that mask unset and the Haswell OpenBLAS target unchanged, the predicted amounts and both score summaries differ. This is a numerical replay diagnostic, not a new test or model improvement.

| Output | Rows | Mask off | Mask on |
| --- | ---: | --- | --- |
| Membership | 3,017 | Identical CSV | Identical CSV |
| Predictions | 1,880 | Fails original comparison | Identical CSV |
| Metrics | 35 | Fails original comparison | Identical CSV |
| Paired contrasts | 14 | Fails original comparison | Identical CSV |

The off case reproduces seven MAE discrepancies, with the largest absolute difference $12,321.07, consistent with the [earlier local replay](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/replay/CONTINUOUS_BATCHES_5_10.md). All 14 paired intervals contain zero in both modes. Uncompressed CSV equality is reported for the gzip outputs, not equality of the gzip containers. The original pandas tolerance `rtol=1e-6, atol=1e-6` is unchanged. [Comparison and hashes](COMPARISON.json).

The frozen model code, inputs and archives were Git blob verified at `b0b6edb229d112dd6d11896a512bf1112414e4f6`. Both runs used the same CPython, wheel builds, host and thread settings as the [Batch 11 focused diagnosis](../batch11_numpy_dispatch/REPORT.md). They differ only in NumPy's CPU-feature mask. The implementation does not identify which NumPy kernel causes the divergence. No FY2025 labels, outer validation population changes or frozen writes were involved. We did not rebuild the already-verified Batch 5 geography and wind inputs, retest unrelated batches, or claim that the current expanded notebook now rebuilds everything.

## Targeted replay

Copy the Python files and `INPUT_GIT_BLOBS.txt` into a fresh scratch directory (`scratch` below denotes its absolute path). From a local repository clone, construct only the permitted pinned inputs:

```bash
set -euo pipefail
frozen=b0b6edb229d112dd6d11896a512bf1112414e4f6
mapfile -t paths < <(awk '$2 ~ /^analysis\// || $2 ~ /^research\/results\/hazards\// {print $2}' "$scratch/INPUT_GIT_BLOBS.txt")
git archive "$frozen" "${paths[@]}" | tar -x -C "$scratch"
git show "$frozen:research/continuous/complete_geography/hazard_replay/cohort_features.csv" > "$scratch/recovered.csv"
mkdir -p "$scratch/reference"
for file in membership.csv.gz predictions.csv.gz metrics.csv paired.csv; do
  git show "$frozen:research/continuous/complete_geography/ablation/$file" > "$scratch/reference/$file"
done
cd "$scratch"
while read -r expected file; do test "$(git hash-object "$file")" = "$expected"; done < INPUT_GIT_BLOBS.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell
env -u NPY_DISABLE_CPU_FEATURES python launch.py mask_off
NPY_DISABLE_CPU_FEATURES=X86_V4,AVX512_ICL,AVX512_SPR python launch.py mask_on
python compare_batch5.py
```

The wrapper runs the original ablation script's entrypoint unchanged. The reused geospatial compatibility helper supplies five unchanged literals from archived source and exposes no geospatial functions. No geospatial operation was run. See the numeric build fingerprint receipt for the test environment. With all original geospatial dependencies installed, the workflow can run the original ablation entrypoint directly; that extra environment was not used here.
