# Simpson Road wildfire: five clocks for one warning

**Status:** one historical fire, primary documentary evidence and independently reproduced clock arithmetic. No raw forecast edition, independently timed delivery, perimeter skill or operational lead-time admission. The event is separate from the prior Maui weather-clock audit and from any FEMA-obligation population.

On 31 March 2023, the Oklahoma Forestry Services / NWS Norman case presentation [PDF pp. 17–20](https://okmaps.onenet.net/meetings/2024/10%20presentation%20GICouncil_10-04-24-1.pdf#page=17) describes a chain from satellite-derived hot-spot notification to coordinated warning in Logan County. The [NOAA testbed report Appendix B.6](https://repository.library.noaa.gov/view/noaa/70901/noaa_70901_DS1.pdf#page=82) supplies a separately published approximate ignition time for the same fire; their underlying sources need not be independent. Clock labels below are at minute resolution.

| Clock and source meaning | CDT | UTC | Minutes before displayed warning |
|---|---:|---:|---:|
| Approximate ignition, NOAA retrospective testbed | 13:40 | 18:40 | about 31 |
| Hot-spot notification clock shown on reconstructed slide | 13:47 | 18:47 | 24 |
| Potentially Dangerous Fire Detected, interagency notification shown on slide | 14:06 | 19:06 | 5 |
| Preliminary spread-model/affirmative decision step on slide | 14:10 | 19:10 | 1 |
| Fire warning issuance step shown on slide | 14:11 | 19:11 | 0 |

[Lindley et al., Table 2 and Figure 4](https://repository.library.noaa.gov/view/noaa/69420/noaa_69420_DS1.pdf#page=6) report the same five-minute Simpson Road coordination interval. That interval runs from initiation of the potentially dangerous fire notification to collaborated public warning issue. It is neither ignition-to-warning (about 31 minutes) nor advance notice before impact. The eight printed rows sum to 71 minutes and their mean 8.875 rounds to the reported nine. One row groups two fire names; the paper says 12 warnings for nine fires during 2022–23. It is incorrect to count the eight printed entries as 12 warning editions, independent fire complexes or an all-fire sample.

Figure 4 separates the hot-spot cue, coordination cue, preliminary spread output, warning polygon and eventual surveyed burn shape. The slide labels approximately 3,392 acres while the testbed text estimates 3,000; these numbers are documentary values of differing precision, not aligned nominal fire perimeters. Do not use the final footprint or its eventual area as a feature for any earlier cutoff. Do not treat a model-derived warning polygon as a validation perimeter. Antecedent risk forecasts differ further from incident-scale warnings. The testbed simulation is a retrospective exercise, not an additional observed operational episode.

## Decision cutoff gate

The [clock ledger](CLOCKS.json) marks only ordered source clocks, never infers recipient visibility from their time. At 19:08 UTC, for example, the graphic places both reproduced notifications before the cutoff, but the warning step and preliminary spread-model decision are still later. At 19:11 UTC all four post-ignition stage clocks are nominally reached, but no separately authenticated receipt is available. An attempt to look up an IEM bulletin through the public search interface did not recover the original text/headers; no claim about archive completeness follows. The clock report neither scores advance lead ahead of named assets nor verifies when an alert arrived on an emergency manager's device. Reopen for original message identifiers and complete issue/reception logs, forecast/run bytes and validation polygons with common geometry and temporal support; keep same-day fire episodes grouped as warranted. No FY2025 record or outcome read.

Replay from this directory: `python3 replay.py > replayed.json && cmp replayed.json results.json && node check.cjs`. This independently checks five time conversions, four elapsed gaps, six cutoff counts and the Table 2 mean. A receipt gate of zero here means zero admissible observed receipt timestamps, not zero deliveries.
