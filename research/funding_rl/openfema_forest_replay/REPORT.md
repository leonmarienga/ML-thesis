# Defense note: what the 81.91% result means

**Defensible wording:** “The classifier assigned the correct funding band to 308 of 376 historical declarations. It did not receive each held case’s funding amount as a predictor, but it used mission totals accumulated after declaration. This tests historical classification, not what the model could predict when the disaster was declared.”

The earlier [91.01% reconstruction](../track_a_claim_validity/REPORT.md) matched 830/912 but directly used held funding to decide eligibility for four historical corrections. The 81.91% experiment is a different model and sample. It filters training to earlier fiscal years, purges overlapping event groups and excludes the held outcome from the predictor array. **That removes direct held-target access, not hindsight.** Current mission totals and final workbook amounts are not established as available at the historical cutoff. The historical cohort had also been examined before. Do not call this a leakage-free operational forecast.

| Result | Correct bands | Macro F1 | Exact high bands | $50M-or-more alert hits |
| --- | ---: | ---: | ---: | ---: |
| Historical metadata + eventually accumulated missions | 308/376 (81.91%) | 39.93% | 2/13 | 6/13 |
| Same learner family, metadata only | 272/376 (72.34%) | 25.32% | 0/13 | 0/13 |
| Always guess the lowest band | 266/376 (70.74%) | 13.81% | 0/13 | 0/13 |
| Separate 36-month signed-ledger study, day-30 received-date proxy | 80/135 (59.26%) | 33.50% | 1/11 | 4/11 |

The workbook mission comparison is 9.57 percentage points above its own metadata control and has mean absolute dollar error $18.30M. Overall accuracy does not imply good high-band performance. The separate class-balanced arm achieved 310/376 but had higher mean dollar error ($23.91M); selecting it just because it scored higher would use the examined results to choose the model. The 135-case study has a different target and population, uses a label-maturity proxy and screens mission actions by received date, not verified publication or user receipt. Its day-30 accuracy cannot be subtracted from 81.91% to estimate leakage.

## Why the mission dates are not interchangeable

| Archived initial action | Received and obligated (recorded dates) | Planned work | Timing |
| --- | --- | --- | --- |
| [Dorian surge, VA-19082401-USFS-01](https://www.fs.usda.gov/sites/default/files/2020-07/VA-19082401-USFS%20(003).pdf) | Sep 2, 2019 | Sep 3–10, 2019 | Obligation one calendar day before planned start |
| [Oregon wildfire, 4562DR-OR-USFS-03](https://www.fs.usda.gov/sites/default/files/2020-10/ma_4562dr-or-usfs-03.pdf) | Oct 21, 2020 | Oct 21–Nov 21, 2020 | Obligation on planned start date |

Read sections I, IV and VII together. These examples establish that an obligation can authorize planned work rather than mark work already done. They do not establish actual start, completion, payment or data availability, or how common each ordering is.

## Independent replay receipt

The exact saved experiment script (SHA-256 `3d2f402c33c04d4ea9a069c74f8bcd8a3ade1a8a329988f73f183a39772b098f`) ran under Node 24.24.0 in a fresh output directory with only its four pinned inputs from the supervisor branch. All built-in count comparisons passed. A separate Python scoring pass recovered the confusion matrices, macro F1 and MAE of all 20 arms over 8,988 result rows. The expanded result rows and the saved script are not republished here. No FY2025 data, no new model selection, and no frozen or supervisor artifacts changed.

| Input, fixed supervisor branch | Git blob |
| --- | --- |
| master_openfema_40plus.xlsx | 3330639e57beef9a86c900ad6f574b020eafd235 |
| research/results/hazards/cohort_features.csv | 1274fa8381abc34032b55bba4d78e71999f515a9 |
| research/continuous/horizons/results/historical_actions.csv.gz | 48c51de07c9b89b02a30a82fcb474037d4233dd3 |
| research/continuous/horizons/results/historical_horizons.csv | 13301993d58413be0861f07e32e1535c5ee0b590 |

The original script accepts an input root and a fresh output directory. Run `python -I -B verify.py <output-directory> | cmp RESULTS.json -` afterward. The replay's exact output SHA-256 values are in `OUTPUTS.sha256`.
