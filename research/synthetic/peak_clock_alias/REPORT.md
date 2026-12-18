# Equal runoff volume does not guarantee a comparable observed peak

**RQ2 | Synthetic observation-operator stress test.** Four equal-volume triangular excess-flow pulses with different durations were sampled exactly under the [fixed design](PROTOCOL.md). This varies the measurement operator, not rainfall, model inputs or historical outcomes. The four true peaks are 24, 12, 6 and 4 fictional flow units.

| Cadence | Maximum statistic | Misses at 5 | Misses at 10 | Misses at 20 | Strict peak-rank reversals across pulse pairs |
|---|---|---:|---:|---:|---:|
| 5 min | Instantaneous | 0/15 | 0/10 | 2/5 | 0/30 |
| 5 min | Interval mean | 0/15 | 0/10 | 3/5 | 0/30 |
| 15 min | Instantaneous | 2/45 | 12/30 | 12/15 | 2/90 |
| 15 min | Interval mean | 1/45 | 18/30 | 15/15 | 0/90 |
| 60 min | Instantaneous | 129/180 | 102/120 | 57/60 | 185/360 |
| 60 min | Interval mean | 180/180 | 120/120 | 60/60 | 0/360 |

Thresholds are evaluated against the continuous **instantaneous** peak. A mean-below-threshold row illustrates the error from treating an interval mean as an instantaneous label, not a defect in an averaging gauge. The widest/lowest pulse is a negative control at every threshold. Neither operator can exceed the true peak here; this property need not hold with measurement noise. At 60 minutes, the shortest pulse's sampled peak can range from 0 to 24 with clock phase, while its largest interval mean is only 2 to 4. All interval averages still integrate back to the exact same volume of 240. Hourly means do not invert the constructed true ordering, but they can erase information and should not be used to recover a peak threshold automatically.

**Verification.** All 320 pulse/cadence/phase cases were checked using exact rational arithmetic. Every interval integral from the analytic cumulative function matched trapezoids split at the triangular knots; peak samples matched the formula using the nearest sample. An initial implementation hit self-recursion at the pulse apex; assigning the exact apex to one integration branch fixed it without changing the locked design or dropping a case. Run `python -IB study.py | cmp - CHECK.txt`.

**Thesis use.** A matched physical verification should preserve the source’s sampling operator, cadence, observation support and clock, score model output through the same operator, and report native peak and volume separately when available. Missing a sampled threshold is not the same as establishing no instantaneous crossing. These grid counts are not real-world detection rates, thresholds for road access, evidence of forecasting skill, or disaster-funding labels. No FY2025 outcomes or authentic measurements were used.
