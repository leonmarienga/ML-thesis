# Binary and six-band screens at the same review workload

The [locked protocol](MATCHED_SCREEN_PROTOCOL.md) was saved at commit `6f6460afff03703f260f7f8abb39dcf93907d357` before scoring. All methods ranked the same 376 pre-FY2025 declarations from six earlier-year, episode-purged outer fits. The fixed-six score is the sum of probabilities for the three upper bands, not its selected band or predicted amount. The binary models directly rank the retrospective ≥$50M obligation target and do not estimate dollars.

| Annual quota | Total alerts per arm | Fixed six: hits / false alerts / misses | Binary Extra Trees | Binary logistic regression |
| --- | ---: | ---: | ---: | ---: |
| 5% | 22 | 8 / 14 / 5 | 8 / 14 / 5 | 9 / 13 / 4 |
| **10% (primary)** | **40** | **11 / 29 / 2** | **11 / 29 / 2** | **11 / 29 / 2** |
| 15% | 60 | 11 / 49 / 2 | 11 / 49 / 2 | 11 / 49 / 2 |

At 40 reviews, each method caught the **same** 11 of 13 positive declarations (84.6% recall, 27.5% precision). The binary Extra Trees and logistic arms replaced 5 and 11 of the fixed-six review cases, respectively, without changing any positive decisions. At 60 reviews, all missed the same two positives again. These are identical hit outcomes on the observed positive declarations, not proof of population equivalence: the 13 positives span 11 episode groups, the paired resampling and deletion contrasts are [0,0] because they use those already-fixed decisions, and the cohort has been examined before. The single additional logistic hit at 22 reviews is a secondary descriptive comparison only.

**Interpretation:** a six-band model did not add observed catastrophic detection at matched 10% review capacity in this test. The result is specific to this fixed router and metadata, does not rule out useful bands for other objectives, and does not show that any model should be deployed. In particular, the experiment has the annual candidate list at ranking time; it does not estimate a prospective streaming threshold or decision-time calibrated probabilities. Historical obligations are not damages or humanitarian need. This comparison does not alter the frozen historical 91.01% result or promote a model.

## Reproduction

Use the three pinned inputs and local Python 3.12.14 stack from the [forward band-count workflow](BAND_COUNT_RESULTS.md): NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0. Use the folders and filenames below; replace `band_archive` by a fresh replay directory if desired.

    mkdir -p band_archive
    gzip -dc band_predictions.csv.gz > band_archive/band_predictions.csv
    gzip -dc band_results.json.gz > band_archive/band_results.json
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python matched_screen.py pins MATCHED_SCREEN_PROTOCOL.md band_archive rebuilt_screen
    python -I -S verify_screen.py rebuilt_screen
    gzip -dc screen_scores.csv.gz | cmp - rebuilt_screen/screen_scores.csv
    cmp screen_results.json rebuilt_screen/screen_results.json

Two fresh runs produced byte-identical ledgers and summaries. The fixed-six score matched its archived probabilities to 2.22e−16 maximum absolute difference; all 376 held targets and bands were mutated as a fixture, and none of the model scores changed. A separate standard-library verifier checked the 54 year/method/quota combinations, 9 aggregate cells and both paired point/deletion contrasts. The uncompressed score hash and fold results are in the summary. No FY2025 data were read.
