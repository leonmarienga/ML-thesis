# Reconstructing a synthetic swath: lower average error can hide a worse peak

**RQ2 synthetic transfer.** The experiment tests a single broad geometry template as a prior for reconstructing a sparsely observed fictional cross-section. This is motivated by the difference between a recorded track and complete physical evidence, not calibrated on NOAA surveys. The outputs are invented index values, not wind, tornado width in physical units, or the Enhanced Fujita scale. The task is post-observation reconstruction, not forecast issuance.

## Experiment

Each section is discretized at 17 locations, with four observed anchors under either of two prespecified survey supports. Sixty-four new profiles are paired across all held settings. Train on 8, 32 or 128 complete nominal synthetic profiles for each of eight seeds; hold the random seeds, test profiles and ridge penalty fixed, with disjoint train/test generation. Test nominal profiles, an asymmetric off-center core, and a narrow concealed central core. Two comparators fit nominal data: direct ridge and a template plus a learned residual. Two non-learning controls are spatial interpolation and a fixed-amplitude-family template fitted only to the visible anchors. All methods preserve the same noisy observed cells. The primary error is absolute error on the missing cells, not on awarded damages or people.

### Selected locked comparisons

Values below are medians over the eight training seeds, on the same held profiles, rounded to three decimal places. Negative signed peak error is underestimation.

| Train support and held condition | Missing-cell MAE: linear / template / direct / hybrid | Peak MAE: direct / hybrid | Hybrid signed peak error |
| --- | --- | --- | --- |
| 8, nominal, edge anchors | 1.597 / 1.092 / 0.637 / 0.445 | 1.054 / 0.759 | +0.034 |
| 8, concealed central core, edge anchors | 1.150 / 0.965 / 1.008 / 0.612 | 1.167 / 2.753 | −2.748 |
| 8, concealed central core, spread anchors | 0.504 / 0.498 / 0.403 / 0.433 | 2.481 / 2.937 | −2.937 |
| 128, off-center core, spread anchors | 0.409 / 0.712 / 0.504 / 0.503 | 0.675 / 0.675 | −0.672 |

The hybrid beat direct ridge on missing-cell MAE for all eight training seeds in nominal/edge at n=8, and also for all eight in concealed-core/edge, where its **peak error rose substantially** relative to direct ridge. On concealed-core/spread it lost to direct ridge for all eight seeds at every support size. For off-center/spread, plain interpolation had lower median missing-cell error than either trained comparator at all three sample sizes. At n=128 in nominal/spread, the median difference between direct and hybrid was less than 0.001 and all eight direct fits were better on that metric. Peak and spatial averages are different objectives, and higher sample size under the original law does not create evidence about a hidden core under another law.

Keep the negative and reversed results. This controlled test does not warrant an operational threshold or prediction interval. Simulated sections are not NOAA records, same held profiles across laws are not additional independent disasters, and training seeds are not independent estimates of generalization. A real follow-up needs authenticated comparable survey support and missingness, independent episode-level truth and a separately validated peak objective. No held disaster data or funding outcomes were read. No model promotion.

## Reproduce

Python 3.12.16 and NumPy 2.3.5 were used. `OPENBLAS_NUM_THREADS=1 python -B experiment.py RESULT.csv` then `OPENBLAS_NUM_THREADS=1 python -B verify.py RESULT.csv`; `python -B -I summarize.py RESULT.csv | cmp SUMMARY.csv`. The verifier shares only the locked generated inputs and masks but computes fits using separate augmented SVD least squares plus independent explicit spatial interpolation and elemental means. All 576 metric rows match tolerance, clean repeat CSV bytes agree, and a changed key failed. The code, protocol, seed roster, full metric ledger and compact summaries are versioned for reconstruction; the large per-cell prediction arrays can be regenerated.
