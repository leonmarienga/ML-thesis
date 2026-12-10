# Can selectively mature ledgers identify screening performance?

**Result:** No, not in this fictional fixture. The same 16 completed episodes give 83.33% complete-case recall, but full-cohort recall compatible with those records ranges from **50% to 90%**. Precision ranges from **41.67% to 75%** and Brier loss from **7/48 to 5/16**. The 80% recall target cannot be certified or ruled out. This is not a claim about actual FEMA performance.

The frozen alerts cross 12 of 24 episodes. Eight episodes (four alerted and four not alerted) have unresolved outcomes. If x unresolved alerted and y unresolved nonalerted episodes are positive, full precision = (5+x)/12 and recall = (5+x)/(6+x+y). Of 24 predictions at either 3/4 or 1/4, there are 8−x+y threshold mistakes. Each prediction contributes 1/16 if correct and 9/16 if wrong, so Brier loss equals (11+y−x)/48. Each bound is attained by at least one assignment. These are deterministic identification bounds, not confidence intervals.

| What additional information is assumed? | Attainable recall | 80% established? |
| --- | --- | --- |
| None | 50.00–90.00% | Unresolved |
| Exactly four of eight unresolved episodes are positive, identities not known | 50.00–90.00% | Unresolved |
| Audit two unresolved per alert stratum; each audited pair contains one positive | 60.00–80.00% | Unresolved |
| Audit two unresolved per alert stratum; both audited alerted and both audited nonalerted records are positive | 58.33–75.00% | Ruled out |

In the nine possible audit count patterns, four rule out 80%, five leave it unresolved, and none establish it. Those counts are not probabilities. Knowing the pooled positive count exactly can leave the recall ambiguity unchanged; linkage to the alert roster matters. Even then, unresolved outcomes remain unresolved. Do not infer maturity, assume missingness at random, or replace missing ledger actions with aggregate public totals.

**Reproduction:** Run `python run.py && python verify.py` in this folder (Python standard library only). The primary runner enumerates compressed counts and combinatorial multiplicities; the independent checker calculates episode-level metrics over all 256 assignments, checks all 15 reported conditions, and verifies that all 16 fixed audit bit patterns match their count-stratum results. The first checker disagreed on audit completion counts because it pooled bit patterns instead of conditioning on fixed audited identities and outcomes; corrected checker now explicitly verifies both representations. No model fitting, authentic funding labels, FY2025 reads, or Track A changes. A real extension would require a predeclared alert roster, authentically linked comparable signed actions, and proof of the completeness/maturity cutoff; confidence and generalization require separate evidence.
