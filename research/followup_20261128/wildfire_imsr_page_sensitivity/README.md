# Pagination sensitivity after the independent IMSR seasons

The separate [first-page comparison](../wildfire_imsr_validation/) is unchanged. On those now-examined seasons, the only changed inclusion rule was to seek the same named table on page 2 for all 14 dates previously excluded as lacking the page-1 header. Twelve passed the original geometry and national-sum checks plus agreement from an independent PDF text order. Two dates stayed quarantined (August 18 and 20, 2022); the independent extraction did not substantiate the same ten regional values under the fixed rules. The five original national-total discrepancies and the five missing index links were not reconsidered.

The additional 12 report days enabled 160 matched prediction cases, taking 2022 from 550 to 710 of 920 cases. On these 160 new cases alone the challenger was **worse by 7.34 personnel MAE**. The expanded 2022 equal-region MAE was 98.46 vs 92.56, a **6.00%** reduction, compared with the primary capture's 9.11%. The 2024 result (920 cases, 13.11%) did not change. All originally matched case-level paired error differences were identical. Both seasonal reductions remain over 5%, but the 2022 gain shrank under this pagination sensitivity. This is not another independent validation and should be reported alongside the original result. It is a useful reporting-based staffing prediction, not evidence of operational availability, humanitarian need, or a causal benefit.

## Replay

From this directory under the same Git tree:

```bash
gzip -dc ../wildfire_imsr_validation/personnel.csv.gz > original-panel.csv
{ head -1 original-panel.csv; { tail -n+2 original-panel.csv; tail -n+2 added-personnel.csv; } | LC_ALL=C sort; } > expanded-panel.csv
sha256sum expanded-panel.csv
python -B ../wildfire_imsr_validation/validate.py ../wildfire_imsr_personnel/pilot.py expanded-panel.csv fresh
python -B ../wildfire_imsr_validation/check_scores.py expanded-panel.csv fresh/result.json
cmp result.json fresh/result.json
cmp season-gacc.csv fresh/season-gacc.csv
```

Expanded panel SHA-256: `301131494d30bfe0063df119a425b290aec3f66889d36a88688beb1c7042cb5d`. To repeat the extraction, use `python -B rescue.py /path/to/original-extraction rescue-replay /path/to/pinned-nicc-pdfs`; original extraction contains `source-ledger.jsonl` and `personnel.csv`. All PDF bytes are checked against the first-page archive ledger. The separate SQLite scorer confirms both reported metrics and the same threshold decision. All counted data derive from the designated NICC report field. No FEMA data, FY2025 outcomes or protected thesis artifacts were changed.
