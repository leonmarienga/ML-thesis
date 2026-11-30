# RL-12: changing correction rewards and action grids

[Protocol and code lock](https://github.com/leonmarienga/ML-thesis/commit/24b61f5a2a5a55814cc061974d8cdfa86c561a37) preceded scoring. The comparison uses the same earlier-year, episode-purged v1 inner OOF learner input and 376 historical held cases, 13 of which had ≥$50M in the eventual-workbook proxy. No independent cohort, sequential environment, or FY2025 labels were used. This v1 base is the fixed-router specialist from the static study ($88.095M pooled MAE), not the original forward-adapted nested specialist ($32.179M) or frozen historical Track A.

Each cell compares the representative sampled epsilon-greedy seed against a full-information hierarchical policy using exactly the same correction actions and objective. Positive differences mean greater sampled-policy loss in the corresponding units. The 99.167% percentile intervals adjust for six primary contrasts and resample previously observed episode groups; they are retrospective descriptive intervals.

| Training and evaluation loss | Action grid | Sampled minus full-information loss | 99.167% descriptive interval |
| --- | --- | ---: | ---: |
| Dollar MAE ($M) | Relative | +24.779 | +7.012 to +53.921 |
| Dollar MAE ($M) | Additive | +1.496 | +0.448 to +2.782 |
| Absolute log error (log1p of $M) | Relative | +0.0731 | +0.0434 to +0.1045 |
| Absolute log error (log1p of $M) | Additive | +0.0120 | −0.0080 to +0.0320 |
| Double catastrophic underprediction cost ($M-equivalent) | Relative | +14.789 | +3.051 to +36.406 |
| Double catastrophic underprediction cost ($M-equivalent) | Additive | +2.372 | +1.028 to +3.879 |

All six point estimates favored full information and five intervals excluded zero. Crucially, narrowing the gap by switching to the additive action grid did **not** improve dollar accuracy: across the three training objectives, full-information relative actions yielded about $48.5–48.6M dollar MAE; additive actions yielded about $82.4–83.8M. The strongest earlier global amount benchmark remains much lower on this reused comparison population. Additive actions could move a zero base in principle but no fitted arm actually selected a positive adjustment from zero in held predictions. The relative dollar full-information correction reduced ≥$50M threshold hits from 10 to 8 and false alerts from 35 to 22 versus its uncorrected v1 specialist. These threshold outcomes are not calibrated or a policy recommendation; use the separate [matched review workload check](MATCHED_SCREEN_RESULTS.md) for the controlled screening question.

The hypothetical doubled underprediction criterion is not a real cost ratio or humanitarian priority. This study limits the claim to sampled one-step correction with v1 candidates and finite action sets. Labels were available in training to score every action, making information withholding unnecessary for a supervised estimator; no result here proves whether authentic sequential decision data would favor RL. No policy, grid, reward or seed was promoted.

## Reproduction and checks

Use Python 3.12.14, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, and scikit-learn 1.8.0 with the [OOF ledger](OOF_LEDGER.md) inputs. Gzip is decompressed transparently for the previous static CSV.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python reward_action.py rebuilt_oof/candidate_rows.csv oof_receipt.json static_predictions.csv.gz REWARD_ACTION_PROTOCOL.md rebuilt_rewards
    python -I -S verify_reward_action.py rebuilt_rewards
    gzip -dc reward_actions.csv.gz | cmp - rebuilt_rewards/reward_actions.csv
    gzip -dc reward_actions.json.gz | cmp - rebuilt_rewards/reward_actions.json

Two builds were byte-identical. All seven v1 relative dollar correction arms (fixed, full and five sampled) matched original actions exactly and amounts within one cent. The first-run held targets and bands were replaced for all 376 declarations in the mutation test without changing any score-selected action or amount. A separate standard-library check recomputed all 16,168 amount-action rows, 258 overall/tail reward cells, accompanying point metrics and all six primary point contrasts and deletion ranges. The compressed ledger and receipt retain every seed, fold support and fallback, reward trace, available action duplicates and observed loss ties.
