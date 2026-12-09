### 4.24 Real record vintages and fictional decision robustness

Table T26 separates two documentary findings from two fictional replays. The authentic audits do not add labels to the funding benchmark or an independent physical performance cohort. The two synthetic experiments answer different questions and their counts are not pooled.

Table: Post-release evidence on clocks, censored peaks and lot routing (T26)

| Research question and evidence | Verified result | Qualification |
|---|---|---|
| RQ1, [Sandy mission assignment chronology](https://github.com/leonmarienga/ML-thesis/blob/5bcf5ebb95de5213dddd8b7dc6e5554fbc181d96/research/funding_rl/sandy_dla_vintage/REPORT.md) | The revised DLA instrument was issued as a retroactive replacement; using its performance start as the action date falsely admits it at 21 calendar cutoffs. | Two linked IDs, different scopes and cost shares; no complete signed declaration ledger. |
| RQ2, [Whitesburg gauge loss](https://github.com/leonmarienga/ML-thesis/blob/319782932de1896bdcf194bf1be1e72dc1702424/research/streamflow_vintage/whitesburg_gauge_failure/REPORT.md) | At three illustrative cutoffs, 2/3/5 records pass a filter on any cited dated clock, 0/1/2 pass the alert timestamp filter, and 0/0/0 have verified recipient clocks. | Near-21-ft pre-failure narrative and later 22.0-ft rounded value are not proven to describe the same data vintage. Two impact-onset times reuse gauge crossings. |
| RQ2, [paired peak loss with incomplete observations](https://github.com/leonmarienga/ML-thesis/blob/7f971d91059d836c22baa7c681f96755c48cd03d/research/synthetic/paired_censored_peaks/REPORT.md) | In 4 of 12 fictional severity-linked cases, complete-case evaluation reversed the model ranking. With valid late lower readings, paired bounds resolve 4 of 12 instead of 0 of 12. | Identification for the constructed finite set, not coverage or validation on real episodes. |
| RQ4, [shelf-life routing](https://github.com/leonmarienga/ML-thesis/blob/76280ef8f4c93ecc186145f973d3d751a1a27705/research/synthetic/shelf_life_routing/REPORT.md) | The near-first rule tied both delay-aware optimizers at 232 expected usable arrivals summed over 64 cells. Under longer delays it accepted 152 units versus 138, from the same 240 dispatched. | The near destination accepts every lot in the design, so reserve the longer-lived lots for the far route; this structure limits generalization. |

