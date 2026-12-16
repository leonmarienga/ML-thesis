# Clean forward-model fold rehearsal with fictional inputs

This advances the [offline launch check](../offline_launch_expanded/REPORT.md) from argument parsing to training and inference. It uses the unmodified forward-model and hazard-feature modules from the frozen checkpoint `b0b6edb229d112dd6d11896a512bf1112414e4f6`. Both Git blob identities are checked before importing. A fresh Linux x86-64 CPython 3.12 environment installs the same 20 wheels with hashes, without an index or cache.

## Design and checks

The fixture makes 162 entirely fictional rows with artificial category names, IDs, features and amount bands. One outer fold holds 12 rows. From the 150 earlier rows, it must exclude one shared episode and one case with an end date exactly at the first holdout incident date, leaving 148. The holdout state category is unseen during training, and synthetic numeric features have missing values. The original historical input reader must refuse the small table; the exercise deliberately calls `fit_year` directly to test training without pretending to pass the historical CLI data contract.

The fold executed two nested validation years, 24 tuning entries and 17 prediction variants, including specialist, blend, hazard-expert and single-model baselines. All 204 prediction rows returned finite, nonnegative probabilities summing to one (within floating-point tolerance). Changing every outer-held synthetic band and amount, without altering permitted inputs, left all nine prediction fields exactly equal in those rows. The chosen settings, audit and training roster were also identical. The fixture tests a specific held-outcome channel, not historical feature provenance or every form of leakage. It does not score or promote a model, validate performance, rerun the six-year CLI, retrain on historical data, or touch reserved outcomes.

## Reproduce

```bash
bash replay.sh /path/to/20-hashed-wheels /path/to/frozen/analysis
```

Keep the adjacent expanded-lock directory from the same repository revision, or specify its path as the third argument. Only the two frozen source modules are required from the historic checkout; no raw data, trained model or held-out ledger is required. The complete workbook/geospatial/notebook and historical refit gates remain separate.
