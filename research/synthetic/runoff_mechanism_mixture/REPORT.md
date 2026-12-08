# Simulated runoff: a wetness gate helps only when the routing relationship transfers

**Executed and independently checked. The candidate failed its gate.** This is
a separate fictional experiment from the earlier fixed log-peak physics offset.
We learned a constrained convex weight on whole outlet traces: either one
weight fitted on all nominal training episodes, or weights fitted separately
below and above a predeclared wetness cutoff. Every physical candidate retains
water mass and nonnegative release. The inputs include the entire invented
storm. They are not forecasts or verified information available to a responder.

The [locked protocol](PROTOCOL.md) compares two fixed component reservoirs,
their fixed half mixture, fitted global and wetness-gated mixtures, and a
nonnegative direct ridge. Ridge needs only nominal peak targets, whereas the
fitted mixtures need complete nominal training traces. The held roster has 192
storms (90 dry, 102 wet), with the same forcing and wetness across three
counterfactual mechanisms. The eight training draws, two sizes and three
mechanisms are not independent copies of the held roster.

## Peak error (constructed units)

Peak MAE is first computed per held roster, then summarized by its median across eight
training draws. Deltas below use paired draw differences, not differences of
column medians.

| Training | Held truth | Wetness gate | Fitted global | Fixed half | Direct ridge | Gated minus global; wins |
|---:|---|---:|---:|---:|---:|---:|
| 18 | Nominal | 0.138 | 1.062 | 1.093 | 1.254 | −0.924; 8/8 |
| 18 | Wetness relation reversed | 2.180 | 1.046 | 1.015 | 1.786 | +1.135; 0/8 |
| 18 | Release rates outside prior range | 1.887 | 1.932 | 1.700 | 2.084 | −0.045; 6/8 |
| 72 | Nominal | 0.138 | 1.062 | 1.093 | 0.800 | −0.924; 8/8 |
| 72 | Wetness relation reversed | 2.180 | 1.046 | 1.015 | 1.787 | +1.135; 0/8 |
| 72 | Release rates outside prior range | 1.887 | 1.932 | 1.700 | 1.947 | −0.045; 6/8 |

The gated result beat all three specified controls on all draws under nominal
truth and lost to all three on all draws under reversal. Outside the prior
range, it never beat the fixed half mixture. The fixed slow component had
lower peak MAE there (0.953) but missed 14 of the 17 threshold events.
A low MAE does not certify useful threshold screening.

In the seed 70710, n=72 fit, dry/wet mixture weights were .25/.75. With an
unchanged eight-unit screen the gate made one false high and two misses under
nominal truth (55 positives). Under reversal it made 30 false highs (all wet)
and 21 misses (all dry) across 45 positives. Under slower rates it made 37
false highs and no misses (17 positives). These are constructed decisions,
not rates of warning performance. All fitted weights, thresholds, group metrics
and component controls remain in the compressed ledger.

## Verification and conclusion

The exact protocol was checked into Git before the experiment was run. Two fresh
study executions produced identical uncompressed results. An independent
impulse-convolution implementation, continuous quadratic optimum plus nearest
grid and augmented least squares verified all 864 rows and 9,504 numeric or count
checks at 1e-9, including no exact covariate duplicates or split overlap.

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py /tmp/new_runoff_result
cmp /tmp/new_runoff_result/summary.json SUMMARY.json
gzip -cd ledger.csv.gz | cmp /tmp/new_runoff_result/ledger.csv
python -B -I verify.py /tmp/new_runoff_result | cmp CHECK.json
```

The checker used NumPy 2.3.5. A physically valid candidate can still fail under
plausible direction-of-association reversal. The predeclared gate failed; do not
recommend this gate for field evaluation on this evidence. Further experiments
could test whether independently observed hydrographs justify admitting an
observable regime before applying such weights. No real observations, protected
FY2025 outcomes, funding estimates, or changes to the sealed review package.
