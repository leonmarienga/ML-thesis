# RQ2: what is identifiable about a runoff peak from a rainfall total?

Freeze this finite fictional experiment before generating any results. Distinguish
known within-day forcing (used in the earlier transfer simulations) from a
hypothetical setting in which an archive preserves only a total. The Ahero
daily fields motivate the question; do not use any authentic model values,
fit any empirical distribution, or assume the experiment's bins describe Ahero.

A storm spans six equal bins. In an initial finite unit lattice each rainfall
depth r_i is an integer from 0 to 8. Cross exact total R in {6,12,18,24},
a uniform per-bin upper cap in {4,8}, and optional exact first-three-bin
subtotal in {floor(R/3),floor(2R/3)}. Include total-only and total-with-cap
controls. Also map the nearest feasible constant-profile point (spread total
evenly within each known block using rational fractions); this is a heuristic,
not an extra integer world. Record and do not repair an empty feasible set.

Two stipulated models, exact fractions: excess e_i=max(0,r_i-1); nominal release
=1/2 and alternate release=1/4. For each, store starts at zero; in each of the
six rain and six zero-rain bins, combine preceding store and excess, release
the specified fraction, and retain the balance. Score peak over these 12 bins;
check exact balance including residual store. The lower and upper modeled
peak are attained by enumerable storms. Keep separate each model and their
union; for strict thresholds {1,2,3,4} compare point classification against exact
classification (all exceed, none exceed, or ambiguous). Nominal/alternate
routing is not a probability; every statement is conditional on the exact
declared finite set. Show at least one witness pair where identical permitted
observations imply different threshold status if the enumerator yields one.

An independent implementation generates bounded compositions recursively
rather than Cartesian enumeration, reconstructs flow by impulse convolution,
and compares extremal values, ties, roster counts, threshold status and
mass balance. Check nested-set containment (cap or matched subtotal only
shrinks admissible bounds); include degenerate rosters and preserve failures.
No pilot-based tuning, random holdout, confidence/coverage claim, skill
comparison, authentic inference or promotion. Do not inspect FY2025 or change
any existing benchmark. A later analogue would require independently justified
rainfall intensity/clock constraints and measured runoff, not calibrated
thresholds copied from this study.
