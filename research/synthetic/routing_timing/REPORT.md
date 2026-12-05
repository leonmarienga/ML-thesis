# Same synthetic flood peak, different warning decision

**Implemented, executed and independently replayed. No model promoted.** In the [locked finite experiment](PROTOCOL.md), each forcing path is unchanged but the three modeled travel times shift a mass-conserving routing response. The resulting full-period peak magnitude is identical for all lags in all 96 factorial cells. Yet 73 cells change whether the threshold is exceeded within six hours. None changes the twelve-hour yes/no outcome, because all threshold exceedances occur by twelve hours in this fixture. A validation limited to peak magnitude or the longer window would miss the earlier decision mismatch.

The three distributions favor the middle, fastest, or slowest lag. All use the same forcing, horizon and threshold; each calculation is exact. Loss is the cost of an alert plus the probability-weighted cost of a missed event. Timely alerts are assumed to eliminate that toy miss cost. The nominal mixture and its single-lag control give the same action whenever evaluated here, despite distinct risk estimates. Uniform mixing helps under the fast shift at alert cost 0.2 but modestly worsens the nominal and slow cases at that cost; it gives the same action as the single lag at 0.4 and 0.6. Thus uncertainty representation alone does not show a decision improvement.

| Six-hour rule at cost 0.4 | Alerts | Nominal loss | Fast-shift loss | Slow-shift loss |
|---|---:|---:|---:|---:|
| Persistence | 0.0% | 0.46007 | 0.59028 | 0.21007 |
| Single lag / nominal mixture / uniform mixture | 50.0% | 0.24340 | 0.37361 | 0.24340 |
| Bounded over all three distributions | 76.0% | 0.30417 | 0.30417 | 0.30417 |
| Correct-regime comparator | Varies | 0.24340 | 0.30417 | 0.21007 |

At cost 0.4, the bounded rule drops the largest loss across these three settings from 0.37361 to 0.30417 relative to the nominal mixture, but increases nominal loss by 0.06076 and gives zero missed-event mass only under the specified support. Its slow-shift loss exceeds even persistence. At 0.2 and 0.6 its largest losses are 0.15208 and 0.45625 versus 0.27361 and 0.47361 for the nominal mixture. The rule minimizes per-path worst-case conditional loss over the *declared* ambiguity set; it is not a claim about out-of-support lags, real costs or operational alerting. The comparator knows the evaluation distribution, not the individual true lag. At twelve hours all non-persistence rules coincide. Those longer-window scores are not evidence of earlier notice or more preparation time.

The [96 recorded diagnostics](diagnostics.csv) include full peaks and both binary targets at each lag. The [108 exact evaluation rows](evaluation.csv) include missed mass, alerts and excess loss over the correct-regime comparator for every cell in the analysis plan. This is a factorial sensitivity grid, not independent storms. Forcing is perfectly supplied, one common lag affects all pulses, storage and geometry are simplified, and no real frequency or harm is inferred. An authentic successor would lock the issue time, forcing vintage, threshold datum, gauge and observation clock; score time-to-exceedance and missed-in-window alongside peak error; and compare on chronological, independent events before deployment or transfer claims. No Track A, FY2025, funding, aid or participant data read.

## Replay

Using Python 3's standard library:

```sh
python -B -I -S study.py
python -B -I -S verify.py
sha256sum -c SHA256SUMS
```

The primary method deposits mass into a time array and uses fractional expected loss. The checker independently computes absolute-time convolution, first crossing and integer loss numerators. All recorded diagnostics and scores agree exactly. A separate clean replay restricts the input files to this study.
