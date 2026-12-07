# Synthetic runoff: a total cannot certify peak exceedance

**Executed and independently verified: 24 fixed rainfall-information scenarios, 22 nonempty; no field validation.** The [frozen design](PROTOCOL.md) compares exact bounds under two mass-conserving linear-reservoir stylizations. Use the finite rainfall lattice, thresholds and release fractions as stated, not as hydrological parameters. The earlier multi-fidelity transfer exercise assumed a known six-bin forcing sequence. Here we test what can be certified when only coarser totals and stipulated constraints are given.

Among 88 threshold decisions in nonempty scenarios, the nominal mechanism has 32 ambiguous decisions, the alternate 24, and their union 42. In the union, 14 decisions are strictly above threshold for every admissible storm and mechanism, and 32 never exceed. Threshold decisions share storms and design cells; counts are descriptive, not sample rates or confidence levels. The two empty scenarios (total 24, cap 4, first-half totals of 8 or 16) remain empty with no classification. They are impossible because the only 24-unit six-bin sequence under that cap is all fours.

At total 12, cap 4 and first-half total 4, the nominal lower and upper peaks are 97/64 and 21/8. The exact witness sequences are [2,1,1,3,2,3] and [0,0,4,4,4,0]. They share the reported observations but lie on opposite sides of threshold 2. The alternate mechanism in this same information cell never exceeds 2 (upper endpoint 111/64); the union remains ambiguous. The equal-depth-within-half heuristic gives a peak below 2 under both mechanisms. A firm conclusion from that single temporal profile would therefore discard feasible events even inside this deliberately small model.

Additional verified information can help without solving the problem. At total 12 and first-half total 4, reducing the cap from 8 to 4 lowers the union's upper endpoint from 17/4 to 21/8 and resolves thresholds 3 and 4 as not exceeded; thresholds 1 and 2 stay ambiguous. A cap is useful only if justified and available at the stated decision cutoff. An invented cap cannot turn archived daily rainfall into certified warning evidence.

## Reproduction

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py | cmp RESULTS.json
python -B -I -S verify.py | cmp CHECK.json
```

The independent check generated bounded compositions instead of joining half-storm rosters. It used closed-form impulse convolution and an exact mass balance including residual storage. It reproduced all grouped endpoints, witnesses, ties and 264 threshold states; 72 nested-set checks passed. Bounds are exact only for the specified finite lattice and model set; no probabilities are assigned to profiles or mechanisms. No Ahero, runoff gauge, funding or FY2025 outcome entered the computation. No operational forecast, model improvement, or warning/aid effect is inferred. Keep this result separate from the sealed 67-page package pending a substantive release update.
