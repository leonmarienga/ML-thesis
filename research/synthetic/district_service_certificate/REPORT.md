# Certifying a community service floor from district receipts

**RQ4 | Exact, fictional evidence.** The [earlier study](../equity_partition/REPORT.md) showed that optimizing on district scores can change dispatches. This experiment instead asks what a reviewer can certify from aggregate recorded totals when the dispatch or receipt breakdown is unavailable. It reuses a constructed network, not any historical observations or the earlier optimizer results. See the [fixed protocol](PROTOCOL.md).

For a district receipt total $r_G$ and integer community caps $u_i$, the sharp bounds on credited community receipt $i$ are
`L_i = max(0, r_G − Σ_{j∈G, j≠i} u_j)` and `U_i = min(u_i, r_G)`.
These are sharp because with independent integer capacities the other communities can fill any integer sum from zero to their combined capacity. Verify totals and stock feasibility first. For community integer quota $q_i$, the floor is **guaranteed** iff every $L_i ≥ q_i$. It is **attainable** iff every $u_i ≥ q_i$ and every district total is at least the sum of its quotas. The latter follows by allocating the quotas first and distributing the remaining receipt within spare capacity. If both passing and failing allocations exist, label the result **unresolved**. An inconsistent receipt is invalid, not a service verdict.

| District-level 50% test | Guaranteed | Infeasible | Unresolved |
|---|---:|---:|---:|
| Pass | 1 | 24 | 13 |
| Fail | 0 | 612 | 0 |

These are 650 distinct receipt vectors **within** the fixed partition and cap/stock cells, not independent observations or an estimated field rate. Enumerating latent receipts separately matched every verdict and all component minima/maxima. Five inconsistent input cases were rejected. The implication when the district measure fails follows directly: if every member met half its own demand, their district would also meet half.

For example, with stock 8 and B cap 2, group A received 4 and group BC jointly received 4. Three physical receipt vectors are possible. Allocation (4,2,2) meets every half-demand floor; (4,0,4) produces the same published totals and leaves B unserved. Checking B directly would resolve this example; an optimizer recommendation is not a receipt witness.

**Use in the framework.** A district headline should not show a green community-coverage result unless the fine-scale floor is certified. Report the denominator, clock, commodity, cap provenance and what evidence would resolve an inconclusive result. Unknown demand, disputed receipts, shared route limits, or time-varying capacities require a different feasible set; do not reuse these bounds as exact in those cases. No household receipt or humanitarian effectiveness was established, and no new fund, disaster or human study record was used.

Run `python -IB certificate.py | cmp - CHECK.txt`. Fixed protocol SHA-256: `3667f914756b3a773fc689839a22ac7ebf3781942827c7b77962e2b814040e68`.
