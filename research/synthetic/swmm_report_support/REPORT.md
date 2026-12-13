# Runoff peaks change when the reporting support changes

This analysis decimates the exact one-minute sampled runoff from the [fictional antecedent-state study](https://github.com/leonmarienga/ML-thesis/blob/35eec412c262a301daad7cb5778efda82f1c1ba1/research/synthetic/swmm_antecedent_state/REPORT.md). The [protocol](https://github.com/leonmarienga/ML-thesis/blob/8f5cf06d59c7d15ac2354974ccb4db36caed5c75/research/synthetic/swmm_report_support/PROTOCOL.md) was checkpointed before scoring. No parameters were fitted. The one-minute finite series, not the continuous solution or native solver peak, is the reference.

| Reporting cadence | Largest point-peak loss, fine solver | Below 50 L/s among positive-reference point phases | Below 50 L/s among positive-reference block means | Six-hour day-7 minus day-1 range, matched point phase |
| ---: | ---: | ---: | ---: | ---: |
| 5 min | 8.1039 L/s | 3/45 | 1/9 | 20.0427–23.3647 L/s |
| 15 min | 24.6640 L/s | 21/135 | 2/9 | 15.7878–29.6448 L/s |
| 30 min | 56.3101 L/s | 106/270 | 5/9 | 8.7369–30.2884 L/s |

Nine of 12 probe series crossed the fixed illustrative indicator at one-minute support. All tested coarser point and block peaks are at most the reference peak, so there were no crossings in the opposite direction. Each phase count is an enumeration over the same positive-reference cases; it is not an event probability or a validation sample size. Block columns refer to maxima of means over fixed phase-zero blocks, not instantaneous samples or volume integrals. The coarse numerical solver gave the same threshold-crossing counts and no reversals of the matched six-hour contrast. Its largest losses were 8.1040, 24.6603 and 56.3101 L/s.

The sign of the contrast survived every tested aligned point phase, but its magnitude changed substantially. For a future physical validation, use event timing and aggregation support in the measurement contract, and do not mark short peaks as absent solely because a sparsely sampled series stays below a threshold. These results do not establish field sampling accuracy, Horton drying parameters for actual catchments, or any disaster-warning threshold.

## Verification and replay

Use the two original runs from the pinned antecedent-state repository recipe, or rebuild the fixed SWMM solver and regenerate them. The report directories must contain the 48 detailed S1 reports. The parent RESULTS.json is checked by SHA-256. The current ledger preserves the canonical digest of each reference vector, all phase maxima and every block maximum numerator in printed precision.

```sh
sha256sum -c SHA256SUMS
python -I -B run.py "$REPORT_DIRECTORY" "$PARENT_RESULTS_JSON" | cmp - RESULTS.json
node verify.cjs "$REPORT_DIRECTORY" "$PARENT_RESULTS_JSON" RESULTS.json | cmp - VERIFY.txt
```

Two report sets from separate parent solver builds produced identical analysis bytes. The Node check used a separate time-key parser and one-pass grouping to verify 48 vectors, 2,400 point maxima, 144 maximum block means, and all summaries. Removing a minute from one report fails the Python time-support check. No historical labels, FY2025 records, frozen Track A, or supervisor-review files were changed.
