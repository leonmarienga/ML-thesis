# Controller inputs fixed before policy scoring

This candidate generation stage prepares the static funding controller experiments. It does not train a controller or publish a comparative performance result. The chronological original estimator anchor remains unchanged. Read [STATIC_PROTOCOL.md](STATIC_PROTOCOL.md) for the locked primary comparisons, seeds, actions, rewards, and uncertainty method.

- Fixed earlier-only metadata Extra Trees router and five candidate amounts. Refit all candidates in 6 outer and 18 nested inner folds. The fixed router is not the original archived nested-selection router, so holding this identical router across controllers is required for attribution.
- One row per eligible case within each partition: 376 held predictions and 910 outer-specific inner OOF predictions. An earlier declaration can appear in separate outer development sets; this is neither 910 independent disasters nor a new holdout. Each inner training/validation pair stays inside the already-purged outer training set. All 376 held targets and true bands were changed in a software fixture and none of the candidate amounts or probabilities changed.
- Independent episode support in all three upper **predicted** bands was below ten groups in every OOF fold pool, and always below twenty. This empirically rules out a standalone trained per-band controller in those upper bands under the preregistered support rule, even when some held declarations are routed there. The requested rare-band comparisons should report fallback usage rather than count pooled output as evidence for independent rare-band agents.
- Two generated candidate and fold files were byte-identical. An initial receipt write failed because NumPy scalars were not JSON-serializable; the corrected serializer did not affect identical generated tables. No model acceptance gate was relaxed.

## Replay

Put the three inputs declared in `oof.py` alongside the other pinned RL-01 inputs (see [README.md](README.md)). Use the pinned scikit-learn environment documented there. Run from this directory:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python oof.py pins new_oof > new_receipt.json
    cmp oof_receipt.json new_receipt.json
    cmp candidate_rows.csv new_oof/candidate_rows.csv
    cmp fold_membership.json new_oof/fold_membership.json

The CSV contains archival only FY2016–24 candidate outputs and evaluator labels and is not a production interface. Predictive fitting receives an explicit feature-only frame and never reads those evaluator fields. Future controller fitting must restrict to the current outer cohort's inner OOF rows. No reserved FY2025 outcomes were accessed.
