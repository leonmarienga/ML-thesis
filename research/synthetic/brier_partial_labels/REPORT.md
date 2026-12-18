# Paired probability scoring with unresolved catastrophic labels

**RQ3 | Exact fictional design check, not a new model.** The [fixed nine-slot fixture](PROTOCOL.md) compares two locked probability forecasts on a binary event. The paired Brier difference is candidate minus baseline, so negative favors the candidate. For each unresolved outcome $y_i$, its contribution is $p_{1i}^2-p_{0i}^2-2(p_{1i}-p_{0i})y_i$. With exactly $k$ unknown positive outcomes, the sharp lower and upper scores follow by assigning those positives to the $k$ smallest or greatest slopes respectively. For a verified count range, take the extrema over allowed counts. Divide by the full fixed roster; do not substitute inferred states or subtract endpoints of separate model intervals that may require incompatible labels.

| Evidence available | Candidate minus baseline |
|---|---:|
| Resolved-only diagnostic, different denominator | −0.106667 |
| Six unresolved, any count | [−0.238611, +0.105833] |
| Exactly 1 unresolved positive | [−0.094167, +0.061389] |
| Exactly 2 unresolved positives | [−0.160833, +0.105833] |
| Either 1 or 2 unresolved positives | [−0.160833, +0.105833] |
| Exactly 5 unresolved positives, a sensitivity case | [−0.194167, −0.038611] |

The negative resolved-only score does not identify a winner on the full roster. With no count information, verifying slot 4 minimizes worst remaining range among the six equal-cost perfect checks (width 0.233333). If the unknown positive count is already known to be 1–2, slots 4, 5 and 8 tie (width 0.222222), even though 5 and 8 have smaller disagreement between forecasts. The optimum is conditional on equal verification cost, no mistakes and the exact endpoint/count definition; this is not a review protocol validated on disasters.

**Reproduce:** `python -IB study.py | cmp - CHECK.txt`. All 33 endpoint sets from sorting were checked against independently computing both models' Brier scores over admissible binary completions. The slot count here is not a claim of episode independence in the FEMA data. These are finite-roster identification ranges, not confidence intervals or detection rates. An authentic analysis would require locked predictions and episode accounting, documented label and aggregate-count validity on the exact unresolved roster, chronological separation, and a separate sampling-uncertainty analysis. A publicly reported spending estimate does not verify a signed outcome or an exact count. No FY2025 outcomes, empirical evaluation or candidate promotion.
