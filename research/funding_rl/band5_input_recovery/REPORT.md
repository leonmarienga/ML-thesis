# Band 5 recovery: candidate input verified against its saved archive

The independently saved mission-composition CSV and the exact same-named member of the saved experiment ZIP have the same 3,107,917 bytes and SHA-256 `48ac4da629bfe40b814a5d71b439aa0bc8a8e98a85f1845de3d9e8a674e868d2`. This is corroboration between two preserves of the input. It does **not** establish byte identity to the expired original Actions artifact. No other member of the experiment ZIP was read. The file has 751 feature columns plus its declaration key, with one row per each of the 971 FY2010–24 declarations. The scale-file join covers all six declarations required for the replay (19 of 912 overall; original missing-area behavior is retained). No reserved FY2025 outcome was opened.

| Distinct archived denominator | Declarations | Source-connected groups | Archived specialist MAE |
| --- | ---: | ---: | ---: |
| Routed into $200M–$500M by frozen Track A | 6 | 5 | $83.974M |
| True $200M–$500M, evaluator-only selection of broad band | 5 | 5 | $56.411M |

All five true-band rows are in the routed set, and their two archived specialist predictions agree. The sixth row is a misroute. For the same six routed rows, archived routed-median MAE was $89.222M. These are small, historical selections, not an independent improvement claim. Recomputed twice from the pinned released predictions, not from new fits.

The frozen router uses held amounts in historical eligibility rules. The **within-band** wrapper is distinct: it chooses one of two monetary branches using a CatBoost probability and the fixed 0.5 boundary, not the held row's amount. Its historical loader picks column prevalence using the complete composition frame and sees later administrative counts and event context. It is not suitable for a decision-time claim, even if the within-band amount replay matches. Original-stack overall MAE was $5.131M; the later $5.015M came from a separate research-only overlay.

## Reproduce and resume

`audit.py` requires the exact saved CSV, saved experiment ZIP, repository-retained Track A base ZIP and frozen scale CSV, plus the pinned cohort. It validates full qualified roster and checks only archived scores. It does not publish declaration-level data or Library links. The first audit checked an unverified assumed intersection and rejected it; the recorded check derives the actual intersection from the accepted artifact.

For a fresh fit, prepare the exact original helper and wrapper as indicated in [the pinned original workflow](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/.github/workflows/nonbio-final-830-accepted-amount-stack.yml). The recovered legacy helper and scale CSV are pinned to `f5d236e1531a44ee21fe181387e91efa9f4bcec9` of the historical mission-composition branch; the specialist wrapper is pinned to frozen `b0b6edb229d112dd6d11896a512bf1112414e4f6`. Use the exact 971-row workbook and execute `python -I -B replay.py INPUT_DIR CODE_DIR VERIFIED_WORKBOOK OUTPUT_JSON` in a fresh authorized scratch environment. It refuses unknown inputs, constrains the workbook's year keys before label-bearing data access, compares both archived groups by exact branch and amount within one cent, and tests invariance when mutating held-year amounts. Record package versions and differences without weakening parity. **Fresh fit did not run:** approved cloud runtime lacks CatBoost and LightGBM. The original workflow did not lock versions, and no substitutes were used. No change to the frozen router or supervisor review package.
