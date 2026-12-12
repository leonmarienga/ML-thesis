# A wider, higher-input probe can hide the wrong physics when calibration is pooled

**Synthetic only; exact factorial verification.** The previous [noiseless experiment](../physical_observation_cap/REPORT.md) asked whether a higher input can distinguish a capped sensor from a physically capped response. This extension adds finite readout error, rounding and instrument-level offsets, with the same number of measurements in the low and high designs. It asks when sharper envelopes are justified, not which real sensor to deploy. See the [prior-locked protocol](PROTOCOL.md).

## Supported response laws

Under the correct offset structure every one of the five fitted laws was retained in all compatible calibration settings, and all held values were covered. For the same instrument, pairing the high probe with shared-offset inference (P) reduced mean envelope width from 14.571 to 0.011 fictional units. Treating the probe as a separate instrument (G), or ignoring shared offsets entirely while preserving the same marginal readout bounds (I), gave 1.086 units on the high probe. G and I happen to tie on this roster because the low-range readings do not distinguish the curves; that is not a general equivalence.

| True instrument relation / high-probe method | True law retained | Held-value coverage, all held slots | Abstained slots | Ambiguous at 38 | Wrong decisive at 38 |
|---|---:|---:|---:|---:|---:|
| Shared / P | 1,920/1,920 | 13,440/13,440 | 0 | 8 | 0 |
| Shared / G | 1,920/1,920 | 13,440/13,440 | 0 | 768 | 0 |
| Separate / G | 5,760/5,760 | 40,320/40,320 | 0 | 2,304 | 0 |
| Separate / falsely pooled P | 3,230/5,760 | 24,128/40,320 | 14,168 | 24 | 1,012 |

For separate true offsets, the falsely pooled high-probe rule looks sharp at 0.017 mean width conditional on emission, but misses 2,024 of the 26,152 held values for which it emits. Among 26,128 decisive 38-unit alerts it makes 1,012 errors; abstentions and ambiguous cases are not counted as decisions. The correctly grouped high probe made no incorrect decisive calls in the fitted family at either threshold. Its 18-unit ambiguity fell from 28,800/40,320 with the low probe to 0/40,320 with the high probe.

## Unsupported response laws

- **Slow response:** every high-probe calibration realization rejected all candidate laws, with no alerts or envelope. With the low probe, correct grouping keeps an envelope but covers only 2 of the 7 distinct held inputs. A nonempty envelope is not protection against omitted mechanisms.
- **Late bend:** the chosen high probe is still below the bend, so observations are indistinguishable from the rising law. With a genuinely shared offset, P emits for all 2,688 held slots, covers 1,542 and gives 764 wrong decisive alerts at 38 (out of 2,684 decisions). G covers 2,112 but makes 384 such errors out of 2,304 decisions. With separate true offsets, correctly grouped G still makes 1,152 wrong decisive calls at 38 across 8,064 held slots; 1,152 other slots are ambiguous. More range at a single input does not reveal unseen structure.

## Method and verification

The Python replay groups repeated readout vectors and intersects compatible discrete offset sets. An independent JS verifier walks every input combination, tries each admissible offset arrangement, and recomputes all summaries without grouping repeated readouts. Exactly 21,504 settings, 64,512 method masks, and 84 summary groups agree, including mask nesting, all denominators and all reported numerators. Each physical truth/input pair is intentionally repeated under different nuisance settings. Frequencies characterize this predetermined grid only; they are not uncertainty calibration, estimates of field rates or independent observations. No stochastic fit, data or participant access, benchmark change, or FY2025 outcome access.

```sh
sha256sum -c SHA256SUMS
python3 -I -B experiment.py | cmp RESULTS.json -
node verify.mjs | cmp VERIFICATION.txt -
```

A real transfer study would first document instrument identity, range changes, common calibration, raw uncertainty and decision-time availability; then validate distinct high-input stress cases and omit unsupported structural claims. The estimates do not justify a real alert or model promotion. The sealed review package is unchanged.
