# Locked fictional RQ5 missing-score bounds with stock receipts

Question: when does exact terminal stock constrain a missing minimum-zone service
score, and when would an accounting error create false precision? This is a
simulation of missing *committed shipment evidence*, not a model of withdrawal,
timeouts, rejected submissions or participant missingness. No participant work,
legacy data, live dispatch, frozen benchmark or FY2025 data.

Use the accompanying fixed fictional ledger: two paired sessions per arm
(hybrid and unaided) and three ordered packets per session. Each starts with nine
integer units, no releases, and consumes the actual number shipped. Fictional
two-zone shipment vectors are integer, nonnegative and bounded componentwise
by case capacities (not necessarily equal to demands), with total no greater
than remaining stock. No waste or oversend permitted. Both demands positive.
All feasible reviewed shipments arrive; packet score is the minimum of the
two delivery/need fractions. These are restricted finite contracts for this
study, not a proposal to cull unreachable real zones.

The fixture saves a full fictional truth for validation only and predeclares six
missingness/receipt masks. In blinded enumeration, first remove the listed
committed plans. Use remaining observed plans without changing them. For each
session compute endpoints over all feasible completions with (a) stock continuity
only and (b) exact terminal stock receipt, if available and valid. Compute the
hybrid-minus-unaided realized full-ledger mean bounds by summing session minima
and maxima with signed contrast and dividing by six packets per arm. Compare the
unconstrained [0,1] per-score box and mark whether each interval proves positive,
negative or permits zero; not a confidence interval or causal effect. No
complete-case model or missing-to-zero imputation. Receipt-constrained endpoints
use all feasible completions, not an arbitrarily selected vector. Do not
export per-missing-item completions.

For the one unavailable receipt, do not manufacture stock or assume the hidden
terminal value. For the one deliberately inconsistent receipt, refuse the entire
receipt-based contrast; separately report only the two relaxed intervals. For
all other masks, confirm the full-ledger fictional truth lies in the interval.
Separately lock an independent check using dynamic programming across remaining
integer stock and exact fractions, not the enumeration routine's path search.
Require matching arm-contrast endpoints and support counts, all intersections
nested, and an omitted receipt equal to budget-only in that session. No
re-identification, row reconstruction, operational gain or causal inference.
