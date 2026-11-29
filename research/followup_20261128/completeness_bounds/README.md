# Service floors with incomplete reports: when a bound can be trusted

This independent three-zone, single-stage fixture extends the [request-undercount diagnostic](../request_undercount/). The calculations concern modeled potential service, not delivered relief, demand measurement or an operational threshold. They require verified bounds to justify a real inference. The [design was locked before scoring](https://github.com/leonmarienga/ML-thesis/blob/ca38702e880b65d7e95177fe6dd2b0e0e3449b6c/research/followup_20261128/completeness_bounds/PROTOCOL.md).

## Result with a proof

For a fixed feasible dispatch, the capped service fraction in each zone is nonincreasing in latent need. Taking the least-served zone preserves that monotonicity. With reports R and independent upper ceilings U on need, the lowest floor occurs at D=U and the highest at D=R; those are attainable corners of the assumed rectangular uncertainty set, so both bounds are sharp. With any zone unbounded above, for every finite allocation the infimum of the floor is zero: its zone ratio can approach zero while the minimum cannot be negative. The reporting-only floor is therefore an **upper bound under one-sided undercount**, not a conservative fairness estimate. This does not cover overreporting, duplicate requests, spatially correlated constraints, unknown delivery losses, or zero reports; those require extra assumptions and tests.

## Results from the 300 new synthetic worlds

Same dispatch in all three need regimes for a given world and policy. A maximizes the floor against reported requests; B maximizes the floor against the declared upper bounds. Both have the same capacity, stock, reports, and tie-break. Values are means of world-level ratios. Arm labels describe how the hidden need was generated, not three independent sets of worlds.

| Hidden-need regime | A realized floor | B realized floor | Paired B−A | B better / same / worse | False lower bound, A / B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Valid bounds, random interior | 31.08% | 33.48% | +2.41 pp | 119 / 132 / 49 | 0 / 0 |
| Valid, all zones at their ceilings | 22.77% | 28.45% | +5.68 pp | 198 / 102 / 0 | 0 / 0 |
| Unmodeled extra need in one zone | 26.01% | 30.39% | +4.38 pp | 161 / 116 / 23 | 89 / 79 |

The third arm adds unmodeled need in every world, but it actually breaches a ceiling in 103/300 because some initial draws leave slack. All 168 failed policy-world lower bounds occurred within those 103 worlds; the lower formula can still hold in a breached world if another zone is the bottleneck. The reported floor overstated the interior realized floor in 283/300 worlds for A and 261/300 for B. With valid bounds, B certified at least 50% in 15/300 worlds versus none for A. The same 15 certifications are attempted in the extra-need arm (same observable inputs); two were false. B changed dispatch in 207 worlds. Even in the valid interior arm B lost to A in 49 worlds, despite the mean gain and a +0.66 pp mean difference in overall coverage. The boundary dominance is expected mechanically from optimizing that bound and is not empirical evidence that B is preferable. All percentages depend on this generator, geometry and objective.

**Design consequence:** in the framework, show reported-request coverage as conditional, separate any assumption-based lower estimate, and flag a decision for review when credible finite ceilings or delivery verification are missing. The fixture provides no empirically calibrated ceilings, so do not claim a certified positive floor in deployment or promote B as a validated field policy.

## Reproduce

Python 3.12.14, standard library only. From this directory, run:

```sh
python simulate.py rebuilt
python verify.py rebuilt
(cd rebuilt && sha256sum -c ../SHA256SUMS)
```

Two separate executions produced identical full case and per-seed summary CSVs. The main solver enumerates feasible integer dispatches. The independent verifier does not import it: it checks the optima and tie-break for all 600 policy decisions using feasibility at critical ratios and checks all 1,800 scored rows. Exhaustive tiny-box checks verify attainable endpoints, plus no-missing and invalid-bound examples. Full synthetic cases are reproduced from the three declared seeds; this directory retains the summary and both file hashes. No protected or historical outcomes, participants, or changes to the fixed supervisor release.
