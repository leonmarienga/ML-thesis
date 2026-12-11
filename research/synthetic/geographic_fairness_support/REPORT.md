# A district-level fairness optimum can leave individual sites unserved

In a fictional four-site allocation with eight units and two depots, each of three district maps has **20 equally optimal delivered vectors**. For each map, 11 tied vectors leave at least one site unserved. The same stock and network also permit 40% minimum site fill without sacrificing any of the three district optimum values. This is ambiguity among optimum plans, not a probability of harm or a real distribution result.

| Objective maximized without a site guard | Optimum minimum fill on its own support | Tied receipt vectors | Ties with any zero-service site | Lowest to highest minimum site fill among ties |
| --- | ---: | ---: | ---: | ---: |
| Four individual sites | 40% | 1 | 0 | 40%–40% |
| Districts 12 and 34 | 50% | 20 | 11 | 0%–40% |
| Districts 13 and 24 | 44.44% | 20 | 11 | 0%–40% |
| Districts 14 and 23 | 44.44% | 20 | 11 | 0%–40% |
| Worst across all three district maps | 44.44% | 1 | 0 | 40%–40% |

For example, receipts (0,4,0,4) meet the optimal 50% minimum on districts 12 and 34 while sites 1 and 3 receive nothing. Receipts (2,2,2,2) yield the same district objective and meet the site guard. Total fill is 50% for all 80 feasible vectors. The 40% hard guard requires at least two whole units at each site; here it selects exactly (2,2,2,2). The all-partitions optimum also selects that vector: at its optimum of 4/9 every pair must receive at least four whole units, and each pair’s complement implies it receives at most four.

Optimizing across all district maps happens to recover the site optimum in this fixture, not by a general fairness guarantee. The district partition family is exhaustive only for this four-site, two-pair design; real boundaries, route failures, uncertainty, costs and scarce verification can change the trade-off. Report the denominator and unit of service when displaying a fairness score. When site-level evidence is reliable and material, test a fine-scale floor or explicit tie-break, and report what it costs rather than assuming the cost is always zero.

Run `python -I -B run.py && python -I -B verify.py && sha256sum -c SHA256SUMS`. The depot-flow runner was checked by independent receipt enumeration and integer scores, covering 80 vectors, 400 exact scores and all ten optimum rows. Outputs matched on two runs. The [protocol was locked before scoring](https://github.com/leonmarienga/ML-thesis/commit/770b03f16a8efa17d47956cab2445dc065e76bd0). No participant, actual route, historical financial outcome, or FY2025 records used. Frozen Track A is unchanged.
