# Archived metadata-router replay: near agreement, strict transfer gate closed

The predeclared probability identity gate did **not** pass all six years. No nested-controller data or result was generated. This preserves the independently verified fixed-router static results and the archived RL-01 amount reference rather than relabeling one as the other.

| Environment | Matching outer probability folds at 1e-12 | Argmax disagreements, 376 rows | Largest probability disagreement |
| --- | ---: | ---: | ---: |
| Managed default (scikit-learn 1.8.0, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0) | 3/6 | 30 | 0.437 |
| CI numerical pins (scikit-learn 1.9.1, NumPy 2.5.5, pandas 2.3.3, SciPy 1.18.1) | 5/6 | 0 | 1.1870e-12 |

The training rosters exactly match the archive in all six years. In the default environment the random forest family differed materially for FY2020–21, even when forced to use the original hyperparameters; FY2020 also selected a different leaf-size setting. With the archived CI numerical stack the archived classifier choices all matched and both random-forest folds reproduced to machine precision. This is evidence of numerical-stack sensitivity, not identification of a particular library's change in isolation. The exact archived operating system, full dependency lock and hardware were not reconstructed.

The pinned replay still exceeded the **unchanged** absolute probability tolerance of 1e-12 in FY2022, where the selected classifier is logistic regression. Its maximum difference was 1.1870227023536017e-12. The other five years reached approximately machine precision. A separate decision-only diagnostic found zero argmax changes and zero crossings of the locked 0.60 confidence threshold in the pinned replay; it does not replace probability parity. No intentional changes to the acceptance gate, fold membership or input features were made. All 18 deeper OOF fits and controller comparisons were withheld as required. The staged transfer program rejects that closed receipt before producing a candidate file. No embargoed years, synthetic training labels or unrelated theses were touched.

## Reproduce

Use the source preparation for RL-01, plus the archived `nested_hyperparameters.csv` and `forward_training_roster.csv` under `research/results/forward/` at commit `ac0d631f2e130cd7020f1c6d249882afce198d74`. Their exact Git hashes are in `diagnose_nested.py`. The six archived classification probability vectors come from the same pinned `forward_predictions.csv`. Use one OpenMP and BLAS thread. Run:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python nested_oof.py pins out
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python diagnose_nested.py pins out > diagnostics.json

To reproduce the pinned environment, create an isolated package target from the wheel versions and SHA-256 values in [router-wheel-sha256.txt](router-wheel-sha256.txt) or the pinned CI environment. Do not install over a working global environment. The two compact deterministic evidence archives contain the case-level probability comparisons, selection folds/rosters, exact receipts, parameter diagnosis and confidence decision checks. The predictor only receives eight allowlisted as-run historical predictors. This replay does not establish historical vintage or operational performance.

Next: preserve this numerical residual and do not launch an alternate-controller transfer under the predeclared gate. A distinctly formulated phase can test band-count sensitivity on a common target-blind router while the exact archive environment question remains open. Any later proposal for *decision-function* rather than probability identity must be a separate, explicitly scoped study and may not retroactively change this gate.
