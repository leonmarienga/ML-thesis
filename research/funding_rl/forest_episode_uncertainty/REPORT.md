# Historical forest: the paired accuracy gap is not driven by one episode

On the existing historical comparison, archived metadata plus eventually accumulated mission totals matched 308/376 bands, versus 272/376 for the matched metadata arm. Grouping the records by their 325 pre-existing source-connected episode keys narrowed the paired gap slightly but did not eliminate it. This is new uncertainty analysis of fixed historical predictions, not a new fit, held cohort, validation, or model promotion.

| Historical contrast (mission minus metadata) | Difference | Paired episode-bootstrap percentile range |
| --- | ---: | ---: |
| Exact matches, declaration-weighted | +9.57 percentage points | +4.92 to +14.29 pp |
| Exact matches, groups weighted equally | +8.58 pp | +4.01 to +13.36 pp |
| Macro F1, all six historical bands | +14.61 pp | +7.90 to +21.49 pp |

Of the 325 groups, 53 had more exact matches, 21 fewer and 251 the same. Leaving out one group at a time put the pooled difference between +9.09 and +10.00 pp; the equal-group difference stayed between +8.30 and +8.91 pp. The group keys impose an analysis boundary, not certified independent disasters. The ranges describe resampling this examined cohort, not prospective uncertainty, selection-adjusted intervals, or comparisons against frozen Track A.

The fixed $50M-or-more alert hit six of 13 high-obligation declarations with eight alerts, versus zero hits with four alerts. The positives span only 11 groups and the review loads were not matched. Leave-one-group-out gives five to six mission hits; the metadata arm still hits none. This is not evidence of stable deployment recall or benefit at equal review cost. The predictors include eventual mission summaries, and past workbook labels lack release-vintage certification. No claim about declaration-time skill, FY2025 outcomes, monetary improvement, or humanitarian need follows.

## Reproduce

First reproduce the exact private prediction artifact following the [prior forest audit](../openfema_forest_replay/REPORT.md); this checkpoint does not publish the owner script or any declaration-level predictions. Then run `python -I -B analyze.py predictions.csv cohort_features.csv` on the hash-pinned archived prediction output and cohort file from frozen Track A. The cohort file includes 971 records, of which 59 Biological declarations are excluded before joining the 376-case predictions. The initial explicit size check caught the unfiltered source and stopped before score calculation; the only correction applied that pre-existing cohort exclusion. Results matched across two independent processes (NumPy 2.3.5). A separate direct reaggregation checked every delete-one-group accuracy contrast.
