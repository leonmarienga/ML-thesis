# Score both RQ5 rehearsal policies through the same entry point

Four unchanged [single-commodity reset cases](../rq5_reset_comparator/REPORT.md) were adapted to the [existing arm-neutral scorer](../rq5_common_score/REPORT.md): identity arrival, no extra handling cost, and one unit of cargo/handling per item. Unit commodity weight preserves the same raw zone coverage. Earlier policy priority weights vary **by zone** and are not inserted into the scorer's **commodity** weight. They remain descriptive. This stage does not simulate a third human arm or establish a production end-to-end study.

The import and CLI paths returned exactly the same scores for all twelve plans (three plans per case, including repeated allocations). Independent exhaustive enumeration of 196 feasible allocations agreed with the existing common-score optimizer. All three policies delivered the same total per case; the two optimized plans have identical worst-zone fractions in all four cases. But the exact allocation differed in two tied cases:

| Case | Earlier full sorted-coverage plan | Common-score optimum | Shared worst-zone coverage |
| --- | --- | --- | --- |
| B, closure | 3/3/0 | 2/4/0 | 0% |
| C, route cap | 1/2/2 | 1/1/3 | 20% |

The earlier rule prioritizes the entire sorted vector. The common optimizer prioritizes only the minimum, then total service, number shipped and stable input order. A common endpoint therefore does not make two controllers interchangeable. The second and third sorted coverages and the policy weights matter for interpreting ties. For a future approved study, pin comparator objective, tie-break, score, case data, and stock reset separately. Do not select the tie-break after seeing effect estimates. Code exercised the existing scorer entry point but no participant UI, native browser, or deployment.

To replay, copy `score_dispatch.py` and `exact_comparator.py` from `../rq5_common_score`, and `cases.json` and `results.json` from `../rq5_reset_comparator`, alongside `bridge.py` (all four inputs as of commit `37517dafb2a35e908449cf362e9369e6e03e6a12`). Run `python3 -B bridge.py | cmp - parity.json`. Two runs agreed exactly (ledger hash `2db0f231e56bea7751f41e6715aca8cc2a13203662149ff2e1b78f54b1ba75d2`). No real human or FEMA data, FY2025 access, outreach, or release change.
