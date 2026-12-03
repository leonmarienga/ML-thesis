# Audit the unalerted episodes before claiming recall

**Scope:** Exact decision-support design exercise on a fictional finite roster. No new classifier was built and no actual disaster cases, obligations or labels were read. This differs from the archived matched-workload experiment, which already had retrospective outcome data. It tests whether a future selective verification design could establish recall when ground truth is known for alerts but mostly unavailable for nonalerts.

The [locked design](PROTOCOL.md) assumes 12 alerts with six confirmed positives, six confirmed negatives and 72 unalerted episodes whose outcomes are initially unknown. Let K be missed positives among those 72. Finite-roster recall is 6/(6+K). Under uniform fixed-size sampling without replacement and complete, correct verification, the number X of misses found has mass C(K,x)C(72−K,n−x)/C(72,n). For observed x, invert the lower-tail test by taking the largest feasible K for which Pr(X≤x | K) exceeds .05. This yields a one-sided upper bound for misses and hence a one-sided lower bound for recall. The largest logically possible K without the sampling assumption is 72−n+x. Enumeration is exact; no distribution assumption on future cohorts or observed event-level performance is made.

| Unalerted episodes audited | Misses found | Exact 95% upper miss count | Exact lower recall bound | Logical lower recall bound |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 72 | 7.69% | 7.69% |
| 8 | 0 | 21 | 22.22% | 8.57% |
| 16 | 0 | 10 | 37.50% | 9.68% |
| 32 | 0 | 4 | 60.00% | 13.04% |
| 32 | 1 | 8 | 42.86% | 12.77% |
| 32 | 2 | 11 | 35.29% | 12.50% |
| 48 | 0 | 2 | 75.00% | 20.00% |
| 72 | 0 | 0 | 100.00% | 100.00% |

Auditing only the flagged cases can show **50% precision** in this fully verified alert stratum, but reporting 100% recall among those selected for verification ignores all unalerted outcomes. Even after 32 randomly chosen nonalerts yield no detected misses, the exact lower bound on recall is only **60%**. Under the fictional six confirmed positive count, a precommitted sample with zero misses needs at least **45, 56, or 69 of 72** nonalerts to reach floors of 75%, 85%, or 90%, respectively. Those are conditional sample-size thresholds if no misses are found, not the probability that the audit will reach them, not an audit-cost recommendation, and not prospective coverage. The 90% result is discrete: one possible miss already reduces 6/7 to 85.71%, so that target requires an upper miss count of zero.

The [subset-count verifier](verify.py) independently chooses or skips each of the 72 fixed labels using integer dynamic programming, rather than the [analytic combinatorial formula](run.py). It matched all **182** bounds, **438** fixed-roster coverage calculations, and three conditional sizes. The minimum coverage over all enumerated true totals and six prespecified sizes was **0.950017930**. The [full bounds](BOUNDS.tsv), [coverage](COVERAGE.tsv) and [planning thresholds](PLANNING.tsv) include negative and degenerate cases. Run `python -I -S run.py` then `python -I -S verify.py`.

For an authentic validation plan, identify independent episodes before sampling, lock target and equivalence criteria, randomize which nonalerts are verified, and count every unverified selected outcome. If completeness cannot be assured, report a logical range or a justified missingness analysis instead of borrowing the exact guarantee. No prior robustness result, protocol, FY2025 embargo or reviewed manuscript package changes.
