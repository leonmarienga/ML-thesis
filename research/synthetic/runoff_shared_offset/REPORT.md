# RQ2: modelling a shared offset in early runoff measurements

This fictional test extends the [two-reading partial-identification experiment](../runoff_identified_bounds/REPORT.md) by separating independent reading error from an offset shared between the readings. Its [protocol](PROTOCOL.md) was fixed at 2026-12-10 03:17:21 UTC, SHA-256 `fce1b6e0e3f7459ea8a1bef0542f11837abcf099ec7a9d89af1df55e6dae5249`. The same nominal two-reservoir physics, information cutoff and future-volume target are used across arms. No authentic gauge or funding records are used.

Write the two measurements as `z_i = c_i x + b + e_i`, where `x` contains both nonnegative initial masses, `c_i` is the known nominal coefficient row, `b` is a common additive offset and `|e_i| <= 0.5`. With no bound on `b`, subtracting eliminates it: `|(z_1-z_0)-(c_1-c_0)x| <= 1`. With `|b| <= 3`, this condition and both individual gross-residual bounds of 3.5 are jointly necessary and sufficient: the three closed intervals for a feasible offset must have pairwise intersections, which for intervals implies a common intersection. If the offset changes, the difference does not eliminate it; unknown physical release rates also change the difference coefficients. An empty feasible set signals incompatible assumptions, not zero discharge.

| World | Tight independent, covered /30 | Wide independent, covered /30 | Shared bounded, covered /30 | Difference only, covered /30 | Difference only, empty / wrong threshold calls |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nominal | 30 | 30 | 30 | 30 | 0 / 0 |
| Compatible common offset | 0 | 30 | 30 | 30 | 0 / 0 |
| Offset above imposed bound | 0 | 24 | 0 | 30 | 0 / 0 |
| Offset changes between readings | 0 | 24 | 0 | 24 | 6 / 0 |
| Physical release rates shift | 14 | 24 | 18 | 18 | 6 / 0 |

With compatible common offset, the bounded shared model retains all 30 truth values and reduces mean width from 11.4115 to 8.6534 versus widening errors independently (same 30 feasible cells). At the fixed threshold, it gives 19 correct conclusive calls vs 14 and no wrong calls. Above its assumed range it has no coverage even among 25 nonempty outputs; it still makes 21 calls, one wrong. The difference-only model retains coverage under the large common offset and makes 19 correct conclusive calls. But it produces six empty intervals under changing offset, and six empty plus six nonempty misses under release-rate shift. In the latter world the wide independent model covers more truth values (24 vs 18) and correctly resolves 18 versus 15 threshold cases. The changing-offset version of the bounded shared model makes five wrong calls (11 conclusive of 30). Failing to see a wrong call does not establish valid intervals. The matched subsets differ across worlds and exclude empty outputs; never read matched width alone as an improvement.

These are factorial cells, not 150 independent storms. By design the initial-volume bracket covers truth, and the simulated offset structure is known to the experimenter, not verified in disaster gauges. Signed bias models, instruments, observation availability and physically credible rates need independent data; preserving explicit abstention and comparing the same coverage denominator are necessary. No forecast promotion, real allocation gain or change to the archived thesis release, Track A or embargo.

Replay (Python 3.12, SciPy 1.17.0 on the checked Linux environment):

```sh
OPENBLAS_NUM_THREADS=1 python -B run.py | cmp - LEDGER.csv
python -I summarize.py LEDGER.csv | cmp - SUMMARY.csv
```

Exact rational vertex evaluation after eliminating the offset matched direct HiGHS optimization with the offset variable (1,200 extrema or feasibility comparisons, absolute tolerance 1e-8 for finite extrema); repeat scoring was byte-identical. The 600-row ledger preserves both generated observations, true projected total, exact endpoints, decisions and errors.
