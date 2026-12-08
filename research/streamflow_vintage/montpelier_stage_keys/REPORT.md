# Montpelier stage vintages: two exact keys agree, two disagree

**Four predeclared stage keys, not a forecast skill evaluation.** The [USGS continuous stage archive for 04286000](https://waterdata.usgs.gov/monitoring-location/USGS-04286000/) returned exactly one approved, unqualified 00065 observation in feet at each [locked key](PROTOCOL.md), all on one series. Exact query URLs are in the response self links. No adjacent samples were substituted.

| UTC sample key | Historical printed stage | Current approved USGS | Comparison |
| --- | --- | --- | --- |
| July 10 14:45 | 12.13 ft guidance/chart; 12.1 ft local warning | 12.13 ft | agrees at both printed precisions |
| July 11 07:45 | 20.33 ft guidance | 20.33 ft | exact |
| July 11 09:45 | 20.58 ft FEMA chart | 20.65 ft | +0.07 ft relative to chart |
| July 11 13:45 | 21.2 ft local statement | 21.07 ft | USGS rounds to 21.1 ft, not 21.2 |

The July 11 last two rows are **different** samples: 09:45 UTC is 05:45 EDT in the FEMA chart, while the warning's 09:45 EDT is 13:45 UTC. The conflicting values remain attached to their own source versions. All four modern records expose the same snapshot modification timestamp; it cannot date or explain any revision or supply an original telemetry clock. No datum correction or revision mechanism is inferred. The archived differences are measurement-vintage discrepancies, not forecast errors.

The historical comparators are [the KTAR and KBTV text products](../montpelier_text/REPORT.md) and [the July 11 FEMA chart](../montpelier_fema_briefing/REPORT.md). The former KTAR guidance clock at 07:55 UTC precedes the disputed 09:45 UTC chart observation regardless of its height. This four-key check supplies a useful caution for physical feature validation without saying which historical version a decision-maker actually received.

Replay the [exact response hashes](SOURCE_SHA256SUMS), then run `python -B -I -S verify.py | cmp RESULTS.json` and `bash independent.sh | cmp EXACT_VALUES.tsv`. The two independent readers check exact sample identities and values; Decimal arithmetic compares the displayed precisions. No other stage keys, event crest, new monetary targets, FY2025 reserved outcomes, skill, field effect or package revision.
