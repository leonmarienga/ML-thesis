# Same-gauge archived discharge diagnostic: Saint Helena

**Result.** In the six prespecified valid hours across three known storm episodes, the archived deterministic export was closer to approved USGS discharge than the archived ensemble median at every hour. This is a bounded negative result for the ensemble *median as a point forecast* on these cases, not a judgment about ensemble usefulness or flood response. Both point methods underpredicted all six observations. The ensemble central 80% span contained five of six values; that count is not a coverage calibration estimate.

| Nominal cycle (12 UTC) | Approved exact-hour matches | Deterministic MAE (cfs) | Ensemble median MAE (cfs) | Inside central 80% span |
| --- | ---: | ---: | ---: | ---: |
| February 26, 2019, object modified after valid times | 2 | 1,134.51 | 1,926.75 | 1/2 |
| January 9, 2023 | 2 | 64.45 | 105.41 | 2/2 |
| February 4, 2024 | 2 | 419.02 | 544.83 | 2/2 |
| Equal episode mean, all three | 6 | 539.33 | 859.00 | 5/6 |
| Equal episode mean, fixed 2023/24 subset | 4 | 241.73 | 325.12 | 4/4 |

The [score protocol](SCORE_PROTOCOL.md) was committed before numeric acquisition; it fixed the lead keys, data identifier, missingness rules and comparisons. Six archive objects matched the previously registered hashes, and all six exact observation rows were Approved station USGS-11456000/00060 with no qualifier supplied. The [result receipt](score.json) preserves the matched values, two point errors, ensemble spans, metadata dates and exact queries. An independent Decimal implementation recomputed six matches from all nine pinned files and records each evaluated member in [the sample ledger](verified-samples.json). Two scorer runs matched byte for byte. No data were imputed or used to fit a model.

**Interpretation and limitations.** Numbers are tied to these archive versions, not to what a planner saw. The **2019** copies have an object modification time after both targets; the **2023/24** copies' earlier times still do not prove first release. The hours are relative to nominal cycle, not authenticated time of receipt. The same forecast center produces both exports; the three events were chosen from described storms, and some gauge peaks were already public in reconnaissance. This is not confirmation on unseen events, a test against decision-time persistence, a common forecast challenge, or evidence that deterministic forecasts generally dominate. No change to the monetary prediction system, frozen Track A or FY2025 outcomes, and no aid needs or delivery implications.

## Replay

Keep the archive, receipt and code in the same working directory. Recover only the six provider ZIPs described in [the acquisition report](REPORT.md). Their current bytes must match the receipt; do not replace archived versions silently. The retained [USGS response archive](napa_usgs_archive.tar.gz) contains the three exact public, bounded responses and request records.

```bash
tar -xzf napa_usgs_archive.tar.gz
python -I -S score_napa.py pinned-inputs receipt.json usgs | cmp - score.json
python -I -S verify_napa_score.py | cmp - verified-samples.json
```

Independent replication would need new, preselected episodes, authenticated forecast release and observation-vintage records, and a proper probabilistic score for distributions. Don't tune weights on these six hours or publish an operational lead-time estimate from archive headers.
