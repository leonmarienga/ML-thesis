# RL-15: archived physical evidence in a fixed-router correction study

The [protocol](PHYSICAL_CONTROLLER_PROTOCOL.md) was committed at `44ea42446b4b1b0ab9a2dda4aed46e253f5824b0` before scoring. The amount-only study holds all metadata route scores and memberships fixed. It changes neither the routing features nor the input state of any correction controller. Every arm uses the same 376 held declarations (325 episode groups, 13 obligations ≥$50M in 11 groups) and the same 910 outer-specific inner OOF rows. This is a new ablation on a reused historical outcome cohort, not new data acquisition or independent validation.

The measured input arm adds maximum sustained wind, minimum pressure, maximum 34-knot radius and burned area to the same field-availability flags. The source code [links HURDAT2](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/analysis/thesis_hazard_features.py) by named storm and qualifying best-track fixes within the recorded incident window and 250 km of the designated area, and links MTBS using agreement on incident/fire name and a single accepted event match. The wind/pressure/radius source is [NHC best-track data](https://www.nhc.noaa.gov/data/index.php); the [MTBS area mapping](https://mtbs.gov/mapping-methods) relies on mapped imagery including post-fire scenes. These values and flags are retrospective with no verified exact clock. A missing value means no admitted match here, not no hazard. Of 376 held declarations, 49 had any of the four fields (21 groups; eight tail declarations). The three cyclone fields each covered the same 48 declarations; burned area just one. Twenty-two linked declarations were routed to the upper bands, whose direct training-median estimates could not change.

| Amount input arm | Uncorrected MAE ($M) | Full-information correction MAE ($M) | Sampled correction, primary seed MAE ($M) |
| --- | ---: | ---: | ---: |
| Metadata only | 88.095 | 48.516 | 73.295 |
| Metadata and availability flags | 88.096 | 48.516 | 78.447 |
| Metadata, flags and values | 88.094 | 48.515 | 68.111 |

- **Primary 1:** Values minus flags changed pooled uncorrected MAE by **−$1,916**; the descriptive 97.5% episode-paired interval was **−$10,837 to +$6,944**. The refits changed 165 case amounts, 18 of which had a linked value; effects on missing rows reflect refitting, not additional local measurements.
- **Primary 2:** The sampled-minus-full correction loss gap narrowed from **+$29.931M** with flags to **+$19.597M** with values. The change was **−$10.334M** (descriptive 97.5% interval **−$26.120M to +$0.870M**). The gap itself still favored full information. Tail MAEs for the three full-information arms were all approximately **$489.3M**, and each produced 8 hits and 22 false alerts at its predicted $50M threshold. Those alerts are not a calibrated or workload-matched prospective policy.

No statistically defended gain or model was promoted. This does not test an enriched router, prove an effect of measured hazards apart from linkage, or rule out a broader time-admissible physical model. The monetary endpoint is an eventual-workbook proxy, not humanitarian need. The study did not read FY2025 outcomes, and no frozen material or fixed supervisor copy changed.

## Reproduction

Same local stack as [RL-12](REWARD_ACTION_RESULTS.md). From this directory start with `pins`, the verified [OOF ledger and membership](OOF_LEDGER.md), and the compressed prior static prediction sheet.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python physical_controller.py pins rebuilt_oof/candidate_rows.csv oof_receipt.json rebuilt_oof/fold_membership.json static_predictions.csv.gz PHYSICAL_CONTROLLER_PROTOCOL.md rebuilt_physical
    python -I -S verify_physical_controller.py rebuilt_physical
    gzip -dc physical_controller.csv.gz | cmp - rebuilt_physical/physical_controller.csv
    gzip -dc physical_controller.json.gz | cmp - rebuilt_physical/physical_controller.json

Two deterministic runs had byte-identical outputs. An independent checker verified 9,024 prediction/action rows, 48 overall/tail MAE cells, both primary contrast point estimates and 22 omission checks. All 376 held outcome/band mutations left predictions and selected actions unchanged; the metadata lane matched v1 correction actions exactly, amounts to one cent, and exact roster receipts in all 24 fits. Upper-band direct estimates were identical across all three arms in the export check. Reproduction of this controlled study is not independent validation of the hypothesis.
