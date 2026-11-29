# Matched exploratory ablation audit — 2026-11-29

Run from repository root with Node.js:
```sh
node research/matched_ablation/run.mjs research/results/hazards/cohort_features.csv work/matched_ablation
node research/matched_ablation/allocation.mjs work/matched_allocation
```
The scripts were executed in a JavaScript tool environment against the retained GitHub CSV (blob 1274fa8381abc34032b55bba4d78e71999f515a9); independent Node replay remains pending. See summary.json, predictions.csv, allocation_summary.json and allocation_cases.csv. No frozen model, historical artifact or FY2025 outcome was changed/accessed.

## Scope
1–7: matched fixed k=15 nearest-neighbor analogues, not exact original Track A retraining. Earlier-year, episode-purged folds FY2019–24, 376 held cases. Training coverage sensitivity excludes declarations before 2012-10-01. Quantile comparator reserves zero as a class and divides positive training targets into five quantile ranges; thresholds fold-local. Sparse experts use training medians. Routing oracle uses actual held label solely as a diagnostic. Probability weights are uncalibrated local frequencies; physical features retrospective. Bootstrap intervals are descriptive, unadjusted for multiplicity. Existing follow-up results in ../follow_up/REPORT.md document the actual forward-adapted specialists and oracle. All held outcomes have been previously studied; no confirmatory claims.

8 and 10: supporting synthetic sequential service simulation with tabular Q learning, 30,000 training episodes and 1,800 independent-seed held scenarios; shared demand estimate is a proxy, not a trained funding model. Budget multipliers 0.4, 0.65, 0.9 apply to fixed reference capacity 24*500, not actual realized need. One training seed, no statistical intervals or independent replication. RL preserved more late service than direct-estimate policy in all six settings but overall service gains only at 0.4. Equal allocation is a heuristic, not a human participant. Original DQN comparison still requires matched replay.

9: no human-participant data generated. Obtain consent/approval as applicable, actual randomized or counterbalanced group assignments, matched scenario sequences and budget releases, timestamped independent human decisions and final assisted decisions, then analyze participant-level effects and uncertainty. Do not treat simulated agents as humans or infer real humanitarian benefit from historical obligation targets.

## Decision
Keep frozen Track A unchanged. New results do not establish a monetary MAE advantage for six-band specialization, multi-view routing, or soft routing. Perfect routing materially reduces error but is infeasible as an operational method. Physical-feature findings are conditional on the tested design. Historical recorded obligations and independently simulated needs are distinct outcomes.
