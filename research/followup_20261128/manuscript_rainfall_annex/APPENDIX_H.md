## Appendix H Archived cyclone rainfall on common land support

### H.1 Design and eligibility

The [locked study](https://github.com/leonmarienga/ML-thesis/blob/175e84637895e9c189915037ac20a120feffa0ad/research/followup_20261128/hrrr_areal_cohort/PROTOCOL.md) compared archived High-Resolution Rapid Refresh (HRRR) second-day rainfall with National Weather Service Stage IV in eight named Atlantic storm families from 2021 to 2024. It excluded the Helene discovery case. Each family used the UTC 12-to-12 day containing the summary time of its selected National Hurricane Center landfall bulletin. The HRRR 12 UTC run initialized 24 hours before the target day. The candidate subtracts the same-run cumulative 24-hour field from the cumulative 48-hour field. The comparator repeats the 24-hour **forecast** amount into the target day. It uses no later observed rainfall.

All three fields were compared at common valid 2 km land-mesh centers within a 50 km disk around the nominal bulletin position. The shoreline mask, centers and weather-source metadata were frozen before evaluating rainfall. This is a retrospective selection of location and period, not a claim that the evaluation area was known when the model run began. Stage IV is a retrospective multisensor analysis, not error-free ground truth. The case series uses no FY2025 outcomes.

### H.2 Results

**Table T18.** Mean rainfall on the common land support, by storm family. Delta is candidate absolute error minus comparator absolute error of the storm's areal mean. All rainfall and error quantities are in millimetres. Negative delta favors the candidate.

| Storm | Centers | HRRR 24–48 h | Forecast persistence | Stage IV | Delta |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elsa 2021 | 1,199 | 44.48 | 9.77 | 54.89 | −34.70 |
| Ida 2021 | 489 | 205.32 | 8.32 | 153.72 | −93.80 |
| Ian 2022 | 820 | 29.82 | 119.35 | 161.31 | +89.53 |
| Nicole 2022 | 1,063 | 59.70 | 4.58 | 65.35 | −55.11 |
| Idalia 2023 | 1,010 | 70.95 | 4.74 | 55.00 | −34.32 |
| Ophelia 2023 | 1,039 | 90.90 | 5.64 | 116.02 | −85.26 |
| Debby 2024 | 993 | 115.13 | 7.62 | 164.78 | −107.51 |
| Francine 2024 | 731 | 92.20 | 84.57 | 115.44 | −7.64 |

All eight cases passed the matching and land-support gates. They were weighted equally: mean absolute error was 39.14 mm for HRRR and 80.24 mm for persistence, with a paired mean difference of −41.10 mm and median difference of −44.91 mm. The candidate was closer in 7 of eight storms. Ian was worse by 89.53 mm; its signed HRRR error was −131.49 mm. The leave-one-storm-out means ranged from −59.76 to −31.62 mm. This range describes how individual storms influence the series, not inferential uncertainty on a broader population. A separate nearest-neighbor warp matched the native-cell calculations on 7,344 common centers and all 24 areal means. The check validates implementation, not independent storms. See the [full result and replay](https://github.com/leonmarienga/ML-thesis/blob/175e84637895e9c189915037ac20a120feffa0ad/research/followup_20261128/hrrr_areal_cohort/RESULTS.md).

### H.3 Limits of transfer

The simple persistence comparator often had little forecast rainfall in the preceding window; the comparison is not evidence against a stronger dynamical benchmark. The purposive cohort does not represent all tropical cyclones or all locations, and areal averaging can hide displacement and local extremes. The archive checks do not establish exact first-public release or receipt of the two HRRR fields. A defensible operational evaluation would require a prospective spatial rule, a verifiable availability clock, a stronger comparator and a separately locked storm cohort. No flood-flow, damage, obligation, need or allocation endpoint was evaluated.
