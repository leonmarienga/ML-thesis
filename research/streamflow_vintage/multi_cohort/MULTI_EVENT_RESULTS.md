# Four-event retrospective streamflow comparison

The [protocol and station windows](MULTI_EVENT_PROTOCOL.md) were locked at `0bd273150f59ad58fe76010b0bdef24cc90c44d2` before opening any downloaded hydrographs. The Louisiana pilot is not included. This is a purposive out-of-sample check relative to that pilot, not an assertion that these basins were excluded from NOAA's original NWM calibration. The comparison uses archived NWM v3 retrospective meteorology and no observed streamflow assimilation in the simulation, versus a fixed 24-hour persistence model of the archived approvals. Neither estimates real forecast performance or first dissemination.

| Event and fixed gauge | Common support | NWM / persistence MAE (m³/s) | NWM / persistence signed bias (m³/s) | NWM / persistence hourly sampled-peak timing error |
| --- | ---: | ---: | ---: | ---: |
| 2013 Colorado, Fort Morgan | 282 / 288; 12 days | 344.17 / 184.79 | +322.66 / −25.63 | −24 h / +24 h |
| 2019 Arkansas River, Muskogee | 285 / 288; 12 days | 4,873.53 / 1,502.68 | −3,857.27 / +460.42 | +122 h / +24 h |
| 2021 Ida in Pennsylvania, Downingtown | 288 / 288; 12 days | 7.69 / 16.33 | −5.97 / −0.14 | −1 h / +24 h |
| 2022 Eastern Kentucky, Whitesburg | 231 / 288; **11 days** | **Withheld** | **Withheld** | **Withheld** |

The candidate that had lower level MAE at both Louisiana gauges did **not transfer consistently**. It lost on absolute level error at Colorado and Arkansas and won at Downingtown. At Downingtown, nearly correct hourly peak timing coexisted with a simulated peak of 189.99 m³/s versus a gauge sample of 421.92 m³/s. Arkansas had a large level/timing failure; regulation is documented but not an identified cause of this result. Kentucky met the 80% row minimum (231 hours) but lacked a matched hour on 29 July UTC and failed the all-days gate. The known gauge destruction makes selective missingness material; the pilot does not infer the missing peak or attribute every gap to the outage. Neither excluding Kentucky nor pooling across orders of magnitude would support a general improvement claim.

## Provenance and independent checks

The [fixed roster](roster.csv) links the four USGS documents. All four gage IDs matched exactly one v3 archive feature (no snapping). Current NOAA metadata agreed for Colorado, Arkansas and Kentucky. The public NOAA metadata endpoint returned 404 for 01480700; that current corroboration is missing, not a contradictory reach ID. Its archive's embedded exact USGS ID is the locked admission route. Four USGS continuous responses returned 1,197, 1,234, 1,249 and 944 total source records in roster order; non-hourly data, ambiguity, missing approvals, and out-of-support hours were not filled. Neither AWS nor USGS retrieval gives a decision-time publication clock. No FEMA labels were used.

Two exact runs produced identical outputs; [independent verifier](verify_cohort.py) reran the time and per-column joins using scalar packed-array offsets, checked 1,152 roster slots, kept four stations in the denominator, and recomputed eligible arithmetic and peaks for three episodes. Raw effective USGS body receipts and hashes for all ten bounded official NOAA data chunks are retained or externally addressable; the large model chunks were not copied to GitHub. Any different archive body needs fresh provenance review.

1. Extract the exact USGS receipts under the study directory: `tar -xzf cohort_usgs_receipts.tar.gz`. Copy the pinned parent directory's `nwm-zmetadata.json` into `raw/`.
2. Put the ten NOAA objects recorded under `model_input_objects` in `cohort_results.json` under `raw/coarse/` as `time-<k>.zst` and `streamflow-<k>.<j>.zst`; confirm SHA-256. `cohort_index.json` distinguishes exact historical archive metadata and imperfect current corroboration.
3. With NumPy 2.3.5 and zstandard 0.25.0, run `python -I score_cohort.py . raw rebuilt` and `python -I verify_cohort.py raw rebuilt .`. Compare the rebuilt CSV and JSON against the committed outputs (the CSV is gzipped). To regenerate the crosswalk, use `index_cohort.py` with the parent archive coordinate chunks, and the exact three current NWPS metadata responses only if their recorded hashes agree. The main score replay uses the pinned index and does not call any data service.

A later synthetic/physical correction experiment must train on new development episodes and evaluate on separate locked data; no adjustment was fit here. An operational forecast experiment needs as-issued forcing and verified release evidence. No changes to the frozen benchmark or supervisor manuscripts.
