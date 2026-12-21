# Comparison viewer: funding band definitions and non-comparable metrics

**Status:** independent static arithmetic check, 21 December 2026. No change to the delivered 108-page ZIP, its viewer, any model or either protected branch.

The pinned viewer's per-band panels use the archived 376-declaration definition. In both the timing and metadata-ablation panels, Band 5 is $200M to less than $500M and Band 6 is $500M or more. The later design sets Band 6 at $1B, leaving $200M to less than $1B in Band 5. The first four declaration bands do not change. The seven DFA mission-level bands concern a different observation unit and initial obligations; neither declaration scheme substitutes for them.

| What can be compared | Admission rule |
| --- | --- |
| Recall, precision, F1 and exact six-band accuracy | Require the same edges and matched cohort, evaluation clock, split and estimator specification. A different upper boundary changes actual labels and may change predictions. |
| Binary ≥$50M | This particular recut leaves the threshold boundary unchanged *if* the underlying actual and predicted amounts, or upper-vs-lower decisions, are themselves unchanged. It does not establish that a retrained model, argmax policy or review quota would be unchanged. |
| USD MAE and R² | Unchanged by relabeling alone for fixed actual and predicted dollar vectors; not comparable across different cases, estimands or refits without a matched evaluation. |
| Frozen Track A | Keep separately labelled historical and outcome-conditioned; no comparison with revised thresholds or forward performance. |

The independent Python audit authenticated the archived aggregate by Git blob and reconstructed **36 metric labels and 90 per-band cells**, including their printed numerators and denominators, from the matched historical confusion matrices. It did not execute the browser, change the application or run a model. The exact viewer is Git blob `8a55403980cef2be6acca09163e26f839518740e` (SHA-256 `ef42cbc7392262b0cd894e1bf19e7a8cb2aee290097b21e94372fc9fbfb64a58`); the aggregate is Git blob `b739f0bd351222a5e0ae339e6abc519815e9d4ed`.

The included two fictional cases provide an exact counterexample: both scenarios yield the same old 6×6 table, but their $1B-band recalls are **1/1** and **0/1**. Thus an old confusion matrix cannot recover revised tail recall. Neither value is a real result. If a historical recut is required, use only verified permitted paired dollar vectors with the same case identifiers and evidence clock. If only old categorical predictions exist, revised predictions are not recoverable without an explicitly different model or rule. Treat any revised evaluation on examined years as retrospective. No FY2025 records or private DFA case data were accessed.

## Reproduce

From the repository root using Python 3.12 or compatible:

```sh
python research/software/comparison_band_contract/audit.py \
  research/software/comparison_viewer/Viewer.html \
  research/software/openfema_evaluation_seed/evaluation.json
```

Keep the edge explicitly visible when adding or comparing metrics in a future viewer edition. No native browser acceptance or new supervisor package is implied by this static check.
