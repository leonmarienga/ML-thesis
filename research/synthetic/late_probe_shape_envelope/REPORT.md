# Later probe placement helps only when the response envelope can represent the bend

**Scope: synthetic identification and uncertainty.** The prior [calibration study](../physical_probe_calibration/REPORT.md) found that added input range could still miss a later change in slope. This experiment keeps one extra measurement in both designs and compares a finite physics roster with a larger set constrained only by a nonnegative bounded slope. The [locked protocol](PROTOCOL.md) fixed both placements, both thresholds, every bend and the outside-shape falsification law before scoring. No data from real storms, institutions or funding models is used.

## Held hinges that the finite roster omits

Each row below has 63,360 calibration-by-input slots. There are five fictional hinge laws; each contributes 11 query points crossed with 1,152 bounded instrument/error settings.

| Probe / inference | Covered physical values | Abstained | At 38: ambiguous / wrong / correct decisive | At 46: ambiguous / wrong / correct decisive |
|---|---:|---:|---:|---:|
| Earlier x=15 / finite roster | 38,016 | 12,672 | 18,432 / 2,304 / 29,952 | 11,520 / 5,760 / 33,408 |
| Later x=24 / finite roster | 11,712 | 48,576 | 0 / 0 / 14,784 | 0 / 0 / 14,784 |
| Earlier x=15 / shape envelope | 63,360 | 0 | 44,928 / 0 / 18,432 | 27,648 / 0 / 35,712 |
| Later x=24 / shape envelope | 63,360 | 0 | 16,128 / 0 / 47,232 | 9,984 / 0 / 53,376 |

With the shape bound valid, the later probe makes **28,800 more correct decisive calls at 38** on the same constructed denominator. At 46 the corresponding gain is **17,664**. Mean envelope width across emitted hinge slots drops from **15.16 to 6.61** physical units. This is better resolution for a broader compatible set in this particular grid, not proof of generalization to new physical systems. At x=24 the finite roster makes no wrong decisive threshold calls on hinges, but this is largely because it abstains. In the 14,784 hinge slots where it emits, its value envelope misses 3,072. A correct binary call does not establish that the physical magnitude was identified.

Both methods cover all 63,360 slots per design when the truth is one of the five finite laws. The later finite probe distinguishes those particular laws and gives a singleton everywhere in that stratum. The wider shape envelope retains 2,688 ambiguous supported slots at threshold 38 and 960 at threshold 46 even with the later probe. Those ambiguities are the cost of allowing responses beyond the finite roster.

## Where the protection fails

In the deliberate response whose slope exceeds the bound after x=17, the earlier shape inference emits on all 12,672 slots but covers only 2,304. At threshold 46 it makes 2,304 wrong decisive calls, 4,608 correct decisive calls and leaves 5,760 ambiguous. The later probe forces both methods to abstain in every slot. Detecting the inconsistency after moving the probe is not equivalent to recovering the omitted law. Before that inconsistency appears in observations, the shape restriction offers no out-of-bound guarantee. Hence the primary scientific result is conditional on valid shape and offset bounds, not a claim about actual alerts.

## Verification and replay

Python enumerates each observation's admissible integer physical values under clipping and bounded meter error, intersects forward and backward reachability, and folds repeated readout vectors with multiplicities. JavaScript independently walks all **25,344** raw nuisance settings and computes extrema from intersecting monotone/Lipschitz cones. All **44** detailed ledgers match, including two disjoint threshold partitions and the full-denominator coverage counts. A single connected curve and nuisance tuple must satisfy the readings before its per-query extrema can enter the envelope; a reported envelope between extrema is not a probability interval. Both designs have the same added measurement count but different input values, not necessarily the same deployment costs. The held responses are evaluations of constructed curves, not independent events or operational performance rates.

```sh
sha256sum -c SHA256SUMS
python3 -I -B experiment.py | cmp RESULTS.json -
node verify.mjs | cmp VERIFICATION.txt -
```

No model promotion, embargoed outcomes, modifications to Track A, or changes to the sealed review package.
