# Catastrophic funding: paired error when the tail roster itself is unresolved

**Status:** Implemented, tested, independently checked by a separate exhaustive implementation. Fictional only; no comparison of real fitted models. [Locked protocol](PROTOCOL.md).

A score on the three mature catastrophic episodes favored the fictional candidate by 20 million units in paired MAE (candidate minus baseline). That does not identify its score on the eventual catastrophic roster: the same unresolved final net amount decides whether an episode is counted and both of its errors.

| Evidence admitted for unresolved episodes | Possible tail count | Sharp paired tail MAE difference | Sharp paired whole-roster MAE difference |
|---|---:|---:|---:|
| None | 3–6 | −50 to +70/3 | −305/7 to +25 |
| U1 certified below 50 | 3–5 | −45 to +15 | −155/7 to +25 |
| Also U2 certified at least 115 | 4–5 | −45 to −11 | −155/7 to +15/7 |
| Also U3 certified at least 120 | 5 | −45 to −29 | −155/7 to −75/7 |
| Withdraw U3 floor as only running gross | 4–5 | −45 to −11 | −155/7 to +15/7 |

All numbers are in fictional million units. Each interval lists extrema of a discrete feasible set, not all intermediate scores or a confidence interval. Negative favors the candidate. Without other evidence, one feasible completion sets U1/U2/U3 to 50 each (all are tail), yielding +70/3; setting each amount at or above both of its forecasts produces −50. The mature-only result is unchanged in both worlds. The valid U2 constraint resolves the tail direction before whole-roster direction. Withdrawing the unsupported U3 gross floor restores the unresolved whole-roster comparison; it does not undo evidence about U1 or U2.

## Method and verification

For fixed predictions b and c and one shared target y, the paired loss d(y) = |y−c|−|y−b| is monotone piecewise linear and constant above both forecasts. Per-row extrema on each supported state therefore occur at interval ends or the constant upper plateau. For a non-tail row the tail contribution is zero. Dynamic programming indexes minimum and maximum attainable numerator by the exact count of tail rows, adding each feasible row state. Divide only by its compatible count; optimize across nonzero counts. An overall contrast separately includes every row. With independently varying supports, the reported extrema are feasible, not just outer bounds. The study fixture has a nonempty tail in all worlds; an authentic empty-tail possibility must be flagged as undefined, never encoded as zero error. Aggregate evidence that ties outcomes across episodes would require a joint feasible set, not this product assumption.

The verifier enumerated 44,921 case/completion pairs and independently recomputed every count-stratified and whole-roster endpoint, using 150 solely as a computational representative of the constant unbounded plateau. Two isolated Python runs reproduce exact output bytes. No seed or third-party dependencies.

```sh
python3 -I solve.py | cmp RESULTS.json -
python3 -I verify.py | cmp VERIFICATION.txt -
sha256sum -c SHA256SUMS
```

## Research decision

For future independent catastrophic cohorts, freeze the forecasts, roster, episode grouping, estimands and label-maturity rules before opening evaluation outcomes. If some final signed obligations remain unresolved, report feasible tail counts, tail and whole-roster paired bounds, and documentary reasons for any floor or exclusion. With no certified floor, leave the outcome unresolved: cumulative gross orders, prior ledger amounts, economic damage and need are not lower bounds on final net obligations. This sensitivity analysis does not replace independent chronological validation or sampling uncertainty for generalization. It does not promote the fixed 20× candidate, alter frozen Track A, certify any early feature or read the FY2025 embargo. Sealed manuscripts and software were not revised.
