# A funding model ranking can depend on one episode's signed accounting revisions

**RQ3 methodology, synthetic only.** Two fixed forecasts U and V are compared at a common hypothetical maturity. The primary metric is episode-weighted paired MAE contrast U minus V; negative favors U. The early-record point contrast is −$3.33M. It is not a verified fixed-maturity estimate. Integer units are $10M. Extremes below are exact over the [fixed fixture](PROTOCOL.md) and not confidence intervals.

| Admissible signed-revision scope | Joint states | Lower and upper U−V in $10M | Sign |
|---|---:|---|---|
| Declaration limits only | 4,160 | −13/3, +13/3 | Unresolved |
| Net changes A=0, B=0; C unknown | 208 | −3, +3 | Unresolved |
| Net changes A=2, B=−1; C unknown | 117 | −4, +8/3 | Unresolved |
| Same A/B, plus C=0 | 9 | −4/3, −2/3 | U lower error |
| Same A/B, plus C=7 | 9 | +2, +8/3 | V lower error |
| Contradictory aggregate A=8 | 0 | Withhold | Infeasible |

Both signs remain possible with A and B fixed to the mixed signed revisions but C unresolved. Without episode C, under the same A/B constraints, U−V is −3/2 to −1/2. Declaration weighting does not remove the C-driven reversal in this fixture. With row limits alone the number of declarations at or above $50M ranges from 2 to 5; under the mixed A/B constraints it still ranges from 3 to 5. A retrospective tail membership inferred from reference amounts is therefore not automatically comparable across accounting vintages. No model was fit or selected; the contradictory case stops rather than silently relaxing labels.

For a declaration with committed forecasts u and v and allowable final target y, the atomic contrast is abs(y−u)−abs(y−v). Enumerate feasible signed adjustments by episode and take extrema of the weighted sums. The endpoints can be added across episodes only because this fixture's constraints separate by episode. All [bounds and attaining signed-revision witnesses](results.json) agree between a whole-case enumeration, a separate episode-wise computation, and an independent Node replay.

**Thesis interpretation:** This demonstrates why the amount and the accounting horizon must be authenticated, and why version uncertainty cannot be resolved by model confidence intervals. Do not apply these invented limits to Sandy, Harvey or any real declaration. Public program totals, announcements, survivor assistance, eventual mission counts, and economic damage cannot substitute for the same matched signed FEMA obligations. A real pairwise ranking still requires complete, comparable authentication or externally defensible bounds fixed before evaluation and independent episodes. No claim about the real fixed 20× candidate changes; no FY2025 or Track A records accessed.

Run `python replay.py && node audit.mjs && sha256sum -c SHA256SUMS`. Python and Node standard libraries only. Two runs produced the same JSON.
