# Quantity and rate marginals do not identify an initial cost band

**Fictional planning diagnostic, not a FEMA fit.** An independent government cost estimate, a contract price, and a signed FEMA initial obligation are different objects. This study asks an earlier question: even if the quantity and rate distributions were known exactly, would they determine how often a scoped cost exceeds a threshold? No, unless their pairing is known or bounded.

One compatible line item uses 1,000 or 1,400 fictional units at USD 6,000 or 8,000 per unit, plus a fixed USD 1 million cost. The 2×2 grid is USD 7.0M, 9.0M, 9.4M, 12.2M (low/low, low/high, high/low, high/high). Only high/high reaches the illustrative USD 10M boundary. The rates and quantities are invented and do not represent any real government schedule or unit of work.

For ten fictional assignments, Q and R count high quantities and high rates, respectively. The number H of high/high cases ranges from max(0,Q+R−10) to min(Q,R): at least the overlap that must occur if the two groups exceed ten combined, and at most the smaller group. Every integer between the endpoints is attainable. If Q=R=5, identical marginals yield 0 to 5 high-cost cases. Independence gives an expected 2.5, not an estimate supported by the marginals alone. Multiplying the two marginal means and adding fixed cost gives USD 9.4M; the cohort mean actually ranges from USD 9.2M to 9.6M in this example, and neither mean identifies the band for an assignment.

## Which record would help?

For each of 49 pairs Q,R=2…8 and miss penalties 1, 2 and 3 (false alarm costs 1), compare four deterministic review rules with no signals, exact scoped quantity, exact scoped unit rate, or both, on the same hypothetical case. A rule maps the observed low/high category to review or no review, has no case identifiers or access to the hidden pairing, and minimizes the worst loss over compatible pairings. Same information quality, no price or delay for obtaining a document; no ranking, capacity constraint or randomized policy. A missing document is not a low value.

| High counts Q,R | Miss penalty | No signals | Quantity | Rate | Both |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3,7 | 3 | 9 | 3 | 7 | 0 |
| 5,5 | 3 | 10 | 5 | 5 | 0 |
| 7,3 | 3 | 9 | 7 | 3 | 0 |

Over all 147 constructed settings, exact quantity alone has smaller worst-case loss than exact rate alone in 51, the reverse in 51, and 45 tie. Each improves on no signals in 102 settings. The symmetry comes from the high/high threshold and symmetric count grid; it is not an empirical statement that the two types of document are equally valuable. Both inputs imply perfect classification by construction only for this cost rule. Real scopes, availability, mobilization, estimating error, overhead, eligibility, cost-share, amendments and partial funding can make even complete cost lines diverge from signed obligations.

This diagnostic explains why a dated, same-scope quantity and matching rate should be joined together rather than sampling them independently or substituting later prices. Weight document acquisition by joint evidence and provenance, not this grid's wins. A future authentic comparison needs a locked mission roster, truly contemporaneous scope and rate (including units, geography, edition, price basis and receipt), signed first action, comparable maturity for later transitions, and episode-separated validation against no-rate and no-quantity controls. [Maui procurement audit](https://github.com/leonmarienga/ML-thesis/blob/a481f608c0af27449b5a28fcfcb7a33870826ccf/research/authentic/maui_procurement_vintage/REPORT.md) did not recover such a price schedule. No assertions about the separately discussed mission cohort or FY2025 outcomes.

## Reproduction

Run `node evaluate.mjs spec.json > rebuilt.json && cmp rebuilt.json result.json`. Closed-form overlap with endpoint loss is cross-checked against enumeration of concrete high-rate assignments and decision mappings generated from observed categories. The paths agreed on 588 minimax values. No model training or historical outcome read.
