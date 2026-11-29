# RQ4: How fixed plans respond to a high-vulnerability delivery delay

**Finding.** On the same 48 artificial transport worlds, a 25% relative reduction in in-horizon arrival yield for the three highest-vulnerability zones reduced the max-min policy's mean least-served-zone coverage by **9.50 percentage points**, from **40.30% to 30.80%**. Max-min still led on least-zone coverage among the three prespecified choices. Rankings of the three policies’ mean scores did not change in the pooled cohort or within any transport regime. Individual-world results can still change.

## What changed and what stayed fixed

We reconstituted both stages' shipments with the pinned [Batch 14 transport implementation](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_transport_pareto.py), [demand generator](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_service_scenarios.py), and all four random streams per world listed in the [archived registry](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/transport_pareto/results/scenario_registry.csv). Efficiency, vulnerability priority and max-min all use the archived 0% floor [preference choices](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/transport_pareto/results/preference_choices.csv). Each of 144 baseline plans agreed with the archived case scores and shipment totals within 2.23×10⁻¹⁶ in service fraction and 9.10×10⁻¹³ in units. Cell-level plans were reconstituted, not archived as unique solutions; agreement of summary metrics does not rule out alternative equivalent plans.

In each already fixed plan, realized yield became 90% or 75% of its baseline yield in the original HIGH vulnerability zones (vulnerability scores ≥0.69), for all five services in both stages. No further dispatch, rerouting, recourse, new choice or random draw occurred. Requests, forecasts, physical capacities, stocks, and shipments stayed fixed. A delivery outside the modeled horizon is unserved for this endpoint; it is not a permanent loss. This differs from the prior [floor/disruption sensitivity](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/transport_pareto/REPORT.md), where disruption regimes can change multiple inputs and policies are evaluated after new dispatch decisions. It also differs from changing the request data or denominators.

## Matched outcomes

All entries are means over the same 48 worlds; change and intervals are in percentage points. The 95% intervals are paired 2,000-draw percentiles stratified by the simulation's survey context and demand family.

| 0% floor policy | Baseline minimum | Minimum at −10% yield | Minimum at −25% yield | −25% change [95% interval] | Worst-zone set changed at −25% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Efficiency | 22.89% | 21.51% | 19.03% | −3.85 [−5.58, −2.42] | 7/48 |
| Vulnerability priority | 8.15% | 8.13% | 7.62% | −0.54 [−1.34, 0.00] | 2/48 |
| Max-min | 40.30% | 36.57% | 30.80% | −9.50 [−11.20, −7.88] | 23/48 |

The max-min minimum fell **15.71 points in normal worlds** (15), **9.84 in delay worlds** (18), and **2.88 in closure worlds** (15), from baselines of 63.21%, 39.68%, and 18.14%, respectively. The smaller absolute loss in closures is not evidence of protection: the baseline was already much lower, and many worst zones had low or zero service. Conversely, a small change in the vulnerability-priority minimum does not imply broadly stable service: its pooled minimum started at just 8.15%.

The high-vulnerability aggregate must scale by the specified factor by construction, and the overall loss equals the shock fraction times baseline high-zone service divided by total demand. Those are verified identities, not empirical effects. Least-zone movement is not a uniform scaling: the shock can move which zone is the minimum. No ranking among the three changed for overall, high-vulnerability, or minimum service in the pooled set or in any transport regime at either shock. In a separate exploratory check after the preregistered analysis, a strict pairwise reversal occurred in **15/48** individual worlds for overall service and **6/48** for least-zone service at the 25% shock (11/48 and 3/48 at 10%, respectively); none occurred for the high-vulnerability aggregate, which scales uniformly. A world is counted once per metric even if multiple pairs reverse. These within-world changes do not contradict unchanged rankings of means. The result cannot assess adaptive responses, unequal delays within the three zones, or actual relief outcomes. It uses no new independent worlds, observed deliveries, participant data, or protected outcomes.

## Reproduce

Recover the seven exact source blobs from a local Git checkout that contains the pinned commit: run python rehydrate_sources.py PATH_TO_CHECKOUT from this directory. The script uses git show with immutable ref:path arguments and checks Git blob IDs. Alternatively use the GitHub connector in base64/byte-preserving mode for each ref:path in sources/MANIFEST.json and save under its listed filename. The larger generated CSVs need not be committed; the reconstructed digests are in REPLAY_RESULT_SHA256SUMS.

From this artifact directory, use Python 3.12.14, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0:

    sha256sum -c PUBLISHED_SHA256SUMS
    OUT="$(mktemp -d)/rq4-arrival-replay"
    DIGEST="$PWD/REPLAY_RESULT_SHA256SUMS"
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py "$OUT"
    (cd "$OUT" && sha256sum -c "$DIGEST")
    python verify_cells.py "$OUT"
    python case_ranking_audit.py "$OUT/cases.csv" "$OUT/individual.csv"
    cmp "$OUT/individual.csv" case_rankings_exploratory.csv

The run reuses only selected definitions from source files verified against Git blob IDs. The existing archived authorities were read, not altered. Inspect evidence/baseline_parity.csv, evidence/regime_summary.csv, evidence/rankings.csv and evidence/cell_evidence.csv for the full checks and uncertainty. A separate standard-library checker recomputes every outcome from the retained shipments and delivery rows.
