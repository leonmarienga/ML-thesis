# Optional manuscript insert: architecture, review capacity, and one-step correction

**Evidence status:** historical research extension; unmerged into the fixed supervisor-review package. This insert supports the funding-estimation question only. Keep the manuscript's main historical benchmarks, simulator results, and constrained claims unchanged. It does not authorize a change to the frozen model, operational thresholds, ethics status, or the FY2025 embargo.

## Chapter 3: methods to insert after the chronological funding protocol

The extension separates two outcomes of the architecture. Point estimation asks how close a dollar prediction is to the retrospective obligation proxy. Screening asks which declarations warrant review when a fixed number can be reviewed. Both reuse 376 held declarations from fiscal years 2019–2024; for each outer year models fit earlier cases after purging any episode shared with the held set. Candidate policies fit only on predictions produced inside that outer training window by earlier, similarly purged inner folds. A predicted band and a binary confidence indicator are allowed as control variables; the true held band and target are not. Using the true band is an evaluator-only diagnostic. These forward folds improve temporal separation but do not make the previously examined years independent of model development.

For screening the event label is `1[y ≥ $50 million]`, an administrative obligation threshold, not a severity or need label. The six-band probability mass above the cut is compared with two direct binary models at the same annual review quota. Each held annual roster is ranked within its own year. The primary quota is the ceiling of 10% of that roster; the assembled lists are not equivalent to a streaming implementation. For one-step correction the action changes a fitted amount without changing disaster outcomes. The negative reward is a static prediction loss, so every training action can be scored from an available training label. The sampled controller and full-information comparator share contexts and action sets; the relative/additive and dollar/log/asymmetric comparisons change only the declared study factors.

## Chapter 4: results paragraph and compact integration table

| Analysis | Main comparison | Interpretation boundary |
| --- | --- | --- |
| Original forward-adapted specialist anchor | $32.179M routed MAE versus $12.063M with held true bands | True-band assignment is an oracle diagnostic, not a deployable gain. |
| Matched band-count comparison | Fixed-three/four/six/eight MAE $30.118M/$30.689M/$88.095M/$86.683M; fold-derived six $20.583M; global hurdle $19.508M | The fixed-six model is a common-recipe sensitivity arm, not the historical selected router. |
| Matched ≥$50M screening | At 40 reviews each, binary logistic, binary Extra Trees and fixed six detected the same 11 of 13, each with 29 false alerts | Neither a prospective operating point nor evidence of population equivalence. |
| Static correction sensitivity | Sampled controller loss was higher in all six matched primary reward/action cells; five adjusted historical intervals excluded zero | Specific to the candidate amounts, fixed data and one-step decision. |

## Chapters 5 and 6: interpretation and conclusion

The historical benchmark is useful for documenting lineage, not for claiming prospective performance. In the forward sensitivity analysis, finer bands were not sufficient for better pooled dollar predictions: the observed advantage of the known-band oracle is not accessible to a router at prediction time. At a common review workload, direct binary models recovered the same historical positives as the fixed-six risk score. The simplest defensible research design can therefore keep risk screening and monetary estimation separate rather than require one architecture to serve both ends. A future prospective study would need a fixed clock, verifiable outcome vintages, independent catastrophe episodes and explicit costs or workload constraints before choosing an alert rule.

A static funding loss is not a humanitarian service reward. Where all counterfactual prediction actions can be scored on training records, sampled feedback offers no data-access advantage; on this data it did not beat the matched full-information controller. This does not resolve whether sequential reinforcement learning would help with authentic, action-dependent relief decisions. An application can display retrospective obligation evidence separately from predictive uncertainty and simulated allocation results without treating any historical dollar number as a measure of unmet need.

**Claim trace:** [anchor](README.md), [timing and inputs](OOF_LEDGER.md), [static pilot](STATIC_RESULTS.md), [band sensitivity](BAND_COUNT_RESULTS.md), [matched screen](MATCHED_SCREEN_RESULTS.md), [reward sensitivity](REWARD_ACTION_RESULTS.md). No additional empirical claims are introduced by this insert. Before a new formal build, update the contents, results table list and review checklist; then re-run the manuscript export and its evidence-link checks. Do not overwrite the existing supervisor copy.
