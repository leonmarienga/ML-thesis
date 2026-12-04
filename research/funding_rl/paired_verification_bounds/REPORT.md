# A better verified-only score can reverse on a fixed outcome roster

**RQ1/RQ3 design rehearsal.** When mature and comparable monetary labels cannot be verified for every episode, score the known cases descriptively, but keep the original cohort in the comparison. This experiment gives a finite-cohort identification interval for the difference between **fixed** amount predictions. The six episodes and nine amounts are entirely fictional. Neither predictor is Track A or the 20× candidate.

## Method

For declaration i, let a and b be the fixed baseline and candidate outputs, and y the same target at the same vintage for both. Let d(y) = |b−y| − |a−y| (negative favors the candidate). If a ≤ b, d is b−a for y≤a, decreases linearly to a−b for y between a and b, and stays at a−b above b. If a>b, swap signs. This proves that endpoints of an authenticated interval for y determine the row's extremes. Unbounded endpoints use the corresponding flat limit. A wholly missing outcome therefore gives [−|b−a|, +|b−a|] even with no absolute upper limit on y. If predictions are identical the paired error difference is zero even when absolute errors cannot be computed.

Average the row intervals within each predeclared episode and then across the fixed episode list with equal episode weights. This interval is sharp for a Cartesian product of row constraints; correlated labels or shared accounting constraints can make it conservative, but must be justified independently. It is an identification interval for this finite roster, not a confidence or predictive interval. Separate genuine sampling uncertainty would still require enough independent episodes. Do not use post-outcome membership to construct the held tail, and do not use lower bounds on expenditures at another vintage as final-net obligations. An envelope enters only after verification that it bounds the same signed target; if weaker, keep it unattributed and unbounded.

| Constructed evidence | Exact declarations / authenticated envelopes | Full-roster interval | Exact-only episode mean |
|---|---:|---:|---:|
| First four episodes exact; remaining two missing | 6 / 0 | −17.50 to +10.83 | −5.00 |
| Three numerical envelopes with no certification | 6 / 0 | −17.50 to +10.83 | −5.00 |
| The same three envelopes certified by stipulation | 6 / 3 | +6.00 to +10.83 | −5.00 |
| Complete constructed outcomes | 9 / 0 | +9.67 to +9.67 | +9.67 |

The initial complete-case score favors the candidate but does not identify the full-cohort sign. With certified envelopes, every compatible completion instead favors baseline. The full outcome score confirms the reversal in the fixture. Uncertified ranges change nothing. No extrapolation from this deliberate missingness pattern to real missingness is warranted.

**Audit use:** with all other bounds fixed, the width of a missing row's contribution is 2·|b−a| divided by episode size and episode count. These gaps can identify which documentation would tighten the *already fixed* cohort interval most, not which cases to drop, where to collect favorable labels or which challenger to tune. If publication involves several challengers or estimating generalization, preregister the analysis separately. No historical funding, actual gain, model promotion or release decision follows. All 143 FY2025 outcomes remain unopened.

## Reproduction

Run `python bounds.py FIXTURE.csv /tmp/paired-results.csv` and `python verify.py FIXTURE.csv /tmp/paired-results.csv`. The independent reference uses direct lattice scoring beyond all tested breakpoints and explicit within/across-episode combinations to attain extrema in the locked fixture. Checked 11,664 accepted and invalid row-domain cases, all four roster summaries and a scenario mutation. Repeated CSV bytes agree. The derivation, not the integer lattice alone, proves the continuous-domain result.
