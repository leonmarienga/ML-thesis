# Archived tropical-cyclone rainfall: the fixed areal comparison

**Result.** Across the eight locked, complete storm families, 24–48 h HRRR precipitation had a mean absolute error of **39.14 mm**, compared with **80.24 mm** for same-cycle forecast persistence. The primary paired difference was **−41.10 mm**. HRRR was closer to Stage IV in seven cases; it was **89.53 mm worse** in Ian and missed the observed areal amount by **131.49 mm**. This is a small, purposively selected comparison against a simple benchmark, not a general skill or decision-time claim.

The candidate subtracts F24 from cumulative F48; persistence repeats F24 in the target day. Entries are areal means on one common 2 km land-center support per family; the reference is the matching retrospective Stage IV analysis. Equal weighting is across storm families, not across pixels. Positive delta means persistence was closer.

| Storm family | Land centers | HRRR candidate (mm) | Forecast persistence (mm) | Stage IV (mm) | Difference in absolute error (mm) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elsa 2021 | 1,199 | 44.48 | 9.77 | 54.89 | −34.70 |
| Ida 2021 | 489 | 205.32 | 8.32 | 153.72 | −93.80 |
| Ian 2022 | 820 | 29.82 | 119.35 | 161.31 | +89.53 |
| Nicole 2022 | 1,063 | 59.70 | 4.58 | 65.35 | −55.11 |
| Idalia 2023 | 1,010 | 70.95 | 4.74 | 55.00 | −34.32 |
| Ophelia 2023 | 1,039 | 90.90 | 5.64 | 116.02 | −85.26 |
| Debby 2024 | 993 | 115.13 | 7.62 | 164.78 | −107.51 |
| Francine 2024 | 731 | 92.20 | 84.57 | 115.44 | −7.64 |

Median delta was −44.91 mm; wins/ties/losses were 7/0/1. Leaving each storm out in turn gave mean deltas from −59.76 to −31.62 mm. This range describes influence in this case series, not a confidence interval. See [the exact scores](scores.json).

## What was verified

- [The pre-specified protocol](PROTOCOL.md), eight-family roster, footprint hashes and GDAL/PROJ versions were saved on GitHub before opening the eight families' GRIB outcomes. All 8/8 passed the archive metadata, bounded message and observation association, and common-support gates; all predeclared land centers were valid and none needed rounding correction.
- The candidate and comparator used the same 16 forecast messages across the eight runs. Stage IV window associations were checked from the byte-level product definition, including analysis versus forecast roles. Files and exact bytes were matched to pinned archive endpoints and ETags. The receipt stores all input range/observation-tar and GRIB hashes.
- An independent calculation using GDAL nearest-neighbor warping onto the locked mesh matched all 7,344 included land-center counts and each of the 24 areal means exactly at the reported precision. It used the same native data; it is an implementation cross-check, not additional storm validation.
- At the site's preflight timestamps, the present two HRRR archive objects for each case were cycle-coherent and present within the archive metadata limit. That does not establish when a given edition first went public or when a decision-maker received it. There were no verified contemporaneous dual-field recipient logs in this test.

## Interpretation and reproduction

The comparator is intentionally simple and tends to be dry before landfall for this selection. It is not a blend, a dynamics-free climatology, a competition against another physics model, or a calibrated baseline. The retrospective bulletin location and clock determine evaluation support, so this is not a replay of an operationally known polygon. Areal means can hide storm displacement and local extremes. Stage IV itself is a multisensor analysis. The result promotes no feature or model, makes no claims about real floods, obligations or aid, and uses none of the reserved FY2025 labels.

Recreate the land supports with [PREFLIGHT.md](PREFLIGHT.md), then run:

    /usr/bin/python3 score.py fresh_footprints ../hrrr_stageiv_discovery/verify.py fresh_raw > fresh_scores.json
    cmp scores.json fresh_scores.json
    /usr/bin/python3 verify_scores.py fresh_scores.json fresh_raw fresh_footprints > fresh_verification.json
    cmp verification.json fresh_verification.json

The software needs GDAL 3.10.3 with its Python bindings, GRIB raster support and PROJ 9.6.0. Source archives may later change; the runner fails closed against the locked archive metadata, and raw federal and shoreline inputs are not redistributed here. An operational claim would need a prospective spatial support and exact availability evidence plus a stronger comparator and a new locked cohort.
