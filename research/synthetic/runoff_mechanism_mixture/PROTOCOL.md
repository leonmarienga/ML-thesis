# Locked simulated runoff-mechanism mixture
## Question and bounds

Unlike the earlier fixed log-peak offset study, this experiment learns
weights on paired, mass-conserving outlet hydrographs, then estimates peak.
Can a predeclared wetness gate fix a wrongly shared mixing weight, and does
it survive a reversal of the relation between wetness and routing? This is
a fictional diagnostics study, not evidence about real forecasts, velocities,
flood probabilities or funding. Do not open any empirical or FY2025 outcomes.

## Generated episodes and mechanisms

Use Python random.Random (MT19937). Draw independent streams with training
seeds 70710 through 70717 (72 episodes each; nested prefixes 18 and 72)
and a single shared 192-episode held stream with seed 80210. For each episode
draw wet = randint(0,100)/100, start = randint(0,3), factor = randint(3,16),
then draw eight randint(0,6) noise values in order. Hour i in range(8) has
rain = max(0, factor - 4*abs(i-start)) + noise. Append eight zero forcing
hours. Before fitting, transform each storm to q_i = max(0, rain_i -
(4-2*wet)). Known complete forcing and idealized wetness are given to all
candidates; this is not a decision-time input assertion.

A reservoir adds excess, releases alpha times post-inflow storage, and
carries the rest. Define slow and fast alpha .20 and .70. Let m(w) be
.20 if wet < .50 and .80 otherwise. Nominal high-fidelity target is
(1-m) slow + m fast, each run at alpha (.24,.63) instead of (.20,.70) to
force imperfect physics transfer. Reversed uses 1-m with the same true
rates. Outside-rate retains m but runs at (.11,.36). The name
high-fidelity here only means different synthetic truth; none is validated.
Fit with nominal target hydrographs or nominal peak only as specified below.
All held domains use the same 192 covariates; do not pool as independent.

## Estimators fixed before inspection

- Fixed slow, fast and half/half using the two low-fidelity hydrographs.
- Global convex weight, one fitted group; and gated convex weight, two
  groups from the wetness cutoff .50 known before fitting. Select the
  smallest minimizing weight in {0,.05,...,1} for mean squared hydrograph
  error on the corresponding complete training traces only. Any absent
  group uses the fitted global weight. No model selection on held episodes.
  Convert all five physical traces to peaks only after mixing. Retain
  terminal storage, check mass balance and nonnegativity for both truth
  and estimated mixtures. Squared trace objective is intentionally
  different from evaluation peak MAE.
- Nonnegative direct ridge: predict peak on intercept and
  (total rain/100, max rain/20, wet). Penalty 1 on the three slopes
  only, using the identical nominal training roster; clip negative peaks.
  It uses peak labels, so is an information-cheaper control; it does not
  estimate traces. The fixed and fitted physical comparisons additionally
  isolate fitting effects without claiming equal label granularity to ridge.

## Checks and reporting

Audit split IDs, new exact duplicate covariate counts (fail on train/held
overlap, retain within-roster duplicates if any), no held labels entering fit,
water mass including residual, counts per group, and weights. Per seed,
size, held domain and all/wet/dry: report peak MAE, signed bias, and false
high/missed high with peak strictly greater than 8 constructed units.
For each size and domain report median per-seed all-stratum peak MAE and
paired gated-minus-global, gated-minus-half and gated-minus-ridge deltas
plus wins/8. Report wet and dry from the full ledger, not a new independent
sample. Require at least six wins and negative median against all three
controls in every domain even to recommend independent field evaluation;
no field/operational promotion on fictional results. Preserve all results,
including reason if a gate is not met. No p-values: seeds vary training, not
the held roster. Independently compute all trace releases via convolution,
grid minimum via the quadratic optimum and nearest candidate with tie rule,
and ridge via a distinct solver. Require all row metrics and selected weights
match to tolerance 1e-9. No protected branches, authentic funding targets,
human-subject data, operational decisions or sealed package changes.
