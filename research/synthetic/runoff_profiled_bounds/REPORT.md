# Runoff uncertainty under alternative routing and bounded sensor bias

This deliberately fictional follow-up to the fixed-rate partial-identification study tests whether profiling over two routing mechanisms and a bounded common sensor bias protects future volume estimates. With identical target bins and cutoff, it also isolates the value of a third early-flow reading. No authentic observation, funding amount, or human outcome is used.

Each candidate pairs two linear reservoirs. Unknown initial masses and a shared sensor bias are constrained by the forcing and early-reading intervals. Exact rational vertex evaluation gives extrema of the remaining target volume for each feasible candidate. We retain the exact union as well as its envelope. Empty means incompatible with the supplied model family and error bounds, not zero runoff.

| Synthetic world, 36 paired cases each | Fixed nominal, two: covered | Nominal + bounded bias, two: covered | Profile two: union / envelope covered | Profile three: union / envelope covered | Profile three: infeasible | Profile two → three: wrong / conclusive threshold calls |
|---|---:|---:|---:|---:|---:|---:|
| Nominal | 36 | 36 | 36 / 36 | 36 / 36 | 0 | 0/33 → 0/34 |
| Bias within bounds | 12 | 36 | 36 / 36 | 36 / 36 | 0 | 0/33 → 0/34 |
| Alternative rates and bounded bias | 1 | 9 | 36 / 36 | 36 / 36 | 0 | 0/30 → 0/32 |
| Unlisted rates and bounded bias | 0 | 3 | 12 / 15 | 9 / 9 | 22 | 0/24 → 0/14 |
| Alternative rates and excessive bias | 0 | 1 | 9 / 9 | 0 / 0 | 34 | 1/16 → 2/2 |

For the covered alternative world, adding the third reading reduced mean envelope width from 3.361 to 1.954 fictional units across the same 36 cases. The third reading made more out-of-family cases visibly inconsistent but did not reliably flag misspecification: in the excessive-bias world the two surviving calls were both incorrect. In the unlisted-rates world, the two-reading envelope counted three cases missed by the actual disjoint intervals. No threshold error there is not evidence of numerical coverage.

These are fixed-case counts, not confidence intervals: the five worlds share the same 36 factorial cells. Full coverage in the first three worlds is expected from construction when all true parameters obey the constraints; it is not empirical calibration. The forcing bounds are centered on truth and no measurement clock is tested. No estimator is promoted. Independent observed storms with supported forcing, rating, sensor-bias and release-rate bounds are required before testing practical use. Preserve the distinction between uncertainty within a mechanism family and uncertainty about the family itself.

Replay from this directory (Python 3.12, SciPy 1.17.0 for cross-check only):
```sh
sha256sum -c SHA256SUMS
gzip -dc results.json.gz > /tmp/profiled-runoff-reference.json
OPENBLAS_NUM_THREADS=1 python -BI study.py --check | cmp - /tmp/profiled-runoff-reference.json
```
Two complete runs matched byte-for-byte; 2,160 HiGHS minimization, maximization or infeasibility checks agreed with exact vertex enumeration. Synthetic mass conserved in all cases. Frozen Track A, all reserved FY2025 outcomes and the sealed review package were not changed.
