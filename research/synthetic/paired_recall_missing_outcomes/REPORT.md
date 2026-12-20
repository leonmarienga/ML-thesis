# What an incomplete audit can establish about paired recall

Predeclare eligible episodes and save both comparators' alert flags **before** verifying any outcomes. Among confirmed positive episodes record count k and new-minus-reference hits d. Each unverified episode's observed alert contrast is −1, 0 or +1, but whether it is truly positive is unknown. Known negatives add neither hits nor positives. A fixed number m of missing positives yields a common denominator k+m for both recalls. Sorting the known contrasts gives the sharp lower and upper ends: choose the m lowest or highest for the respective endpoint. Each choice is feasible when unknown statuses are unconstrained, so the bounds are attainable; taking extremes over m gives sharp unrestricted ends. Interior values are discrete, not asserted attainable.

| Fictional verification pattern | Verified-only recall gap | Sharp unrestricted bounds | If exactly 2 unknown cases are positive |
| --- | ---: | ---: | ---: |
| 3 negative, 2 tied, 1 positive alert contrasts unknown | +25.00 pp | −9.09 to +33.33 pp | 0 to +30.00 pp |
| 0 negative, 4 tied, 2 positive contrasts unknown | +25.00 pp | +16.67 to +40.00 pp | +20.00 to +40.00 pp |
| 2 negative, 3 tied, 2 positive contrasts unknown | 0.00 pp | −22.22 to +22.22 pp | −22.22 to +22.22 pp |

A positive complete-case gap can reverse; if no unknown alert contrast favors the reference, missing positives cannot reverse a strictly positive confirmed difference, though they can dilute it. The same known alert contrasts also prioritize which unresolved records can move the direction of the estimate, but an audit-selected subset alone is not a representative validation sample. No assumption about random verification is used. This is a finite-roster identification result, not a sampling confidence interval, independent model validation, or a false-alert comparison. It requires an independently frozen roster and valid, outcome-eligible, correctly matched labels; it is not a reason to open protected records. No historical or FY2025 outcomes read, and no new manuscript edition issued.

Run `node verify.cjs` from this directory. Prefix sums agree with iterative exhaustive subset enumeration on all 256 assignments to the three fictional rosters and with the published exact numerator/denominator ledger. The source fixtures were fixed in-session before computing. No fitted model, randomized sample or real effect estimate.
