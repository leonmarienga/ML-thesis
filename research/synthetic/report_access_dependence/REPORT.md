# Missing requests can change what “robust” protects

**Exact fictional stress test, not field evidence.** The study extends separate [request-undercount](https://github.com/leonmarienga/ML-thesis/tree/5bfb52550c8264cc1e1fc4229f1d0c5813070e0a/request_undercount) and [joint-route](https://github.com/leonmarienga/ML-thesis/tree/4cd7a243b0cf03c88c506837cb07fd752883f376/research/synthetic/route_dependence) tests. It keeps B's overall request arrival at 1/2 and access at 3/4, but changes how often B can be reached specifically when its report is missing. This conditional access probability, p, ranges from 1/2 to 1. All rules have the same four crates and use the same visible-request decisions. No deployable rule sees actual hidden need, route success or held-out information.

At primary volume weight 1/2, the bounded missing-request rule sends one crate to B and preserves all three for A. The independence rule sends two to B in the missing-request group, leaving two for A. In that group, switching from one to two raises expected minimum coverage by `4p/15` but changes expected useful volume by `p−1`. The utility difference is `23p/30−1/2`, so the ordering crosses at **p=15/23 (65.2%)**. At the assumed lower bound p=1/2, the conservative rule improves worst conditional missing-request utility by 7/60. It is exactly the same action as the simple overflow comparator, not an improvement over that simpler rule.

Across all cases, the conservative rule beats independence in **4 of 11** dependence settings and loses in seven. It never improves all-need expected minimum coverage; its deficit ranges from 1/15 to 2/15. It does improve expected useful volume in ten settings (at most one-quarter crate), tying once. Because changing dependence also changes the visible group's conditional access, optimizing the missing group **does not optimize worst overall utility**. The bounded rule's worst overall utility is 121/60 (2.017), below independence at 43/20 (2.150). At both fixed sensitivity weights 1/4 and 1, bounded and independence choose identical actions and tie in all 11 laws. The law-informed diagnostic is restricted to the missing case and is informative only inside this construction.

The result is a trade-off, not evidence that a particular dispatch improves relief. In this fixture the routes and requests have known marginals and true demand support; real-world admissibility requires evidence about the observation process, correlated outages, capacity, and humanitarian need. No Track A, independent test populations or FY2025 outcomes were accessed. No model or policy is promoted, and neither sealed review archive is changed.

## Reproduction

- [Design and information boundary](DESIGN.md)
- [All 165 expected-score summaries](SUMMARY.tsv)
- [All 1,320 weighted state rows](WORLDS.tsv.xz) and [independent verification receipt](CHECK.json)

```sh
sha256sum -c SHA256SUMS
python -B -I -S run.py worlds.tsv summary.tsv
xz -dc WORLDS.tsv.xz | cmp - worlds.tsv
cmp summary.tsv SUMMARY.tsv
node verify.cjs worlds.tsv summary.tsv | cmp - CHECK.json
```

Python uses rational arithmetic. The independent Node checker uses integer-scaled utilities and independently enumerated actions, tests probability marginal invariance and checks all rows. A changed rule label in one row was rejected. No random seeds, fitting, or confidence intervals are involved.
