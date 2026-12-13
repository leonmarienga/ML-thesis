# A geometry-scaled runoff surrogate transferred better on synthetic peaks, not storage

On the 12 jointly held storm-shape, geometry and depth cases, the predeclared geometry-scaled memory model reduced peak MAE to **13.51 L/s**, from **52.81 L/s** for both the shared-memory and calibrated peak-intensity controls. It still gave a worse peak error than the mean-intensity proxy on the slow geometry alone (**26.67 vs 10.95 L/s**), and it missed most of the water that SWMM still stored at the end of the simulation. This supports a limited synthetic peak result, not a deployed hydrology model.

## Design and metrics

Use the [locked protocol](PROTOCOL.md) and the [pinned official SWMM setup used for the parent fixture](https://github.com/leonmarienga/ML-thesis/blob/858cf6dedd3d5d45faf98b93b2b8fc8d2b8e0af5/research/synthetic/swmm_storm_shape/REPORT.md). All forcings are known design storms over the same **fictional**, fully impervious one-hectare surface. Time labels, quantities, and parameters are encoded in the supplied generator. None of the seven parent fixture outcomes are fitted or pooled into the study. The 48 training simulations used four forcing shapes, three geometries and four training depths. The 54 held cases all use unseen depths, with either storm shapes, geometries, or both also withheld. No complete forcing series appears in both train and test. These are deterministic runs of one simulator family, not independent field disasters or independent validation of SWMM.

Both one-state response models selected a four-minute reference timescale by training MAE alone; the scaled model then varies the timescale with known width, slope and roughness. The through-origin peak baseline used a training-only gain of 0.95424. Loss is the error in the *simulated subcatchment runoff peak*, not timing or surface flooding.

| Comparison | N | Area × mean rain | Area × peak rain | Calibrated peak | Shared memory | Geometry-scaled memory |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Held shapes and depths | 18 | 88.26 | 28.40 | 23.35 | 20.45 | 12.68 |
| Held geometries and depths | 24 | 62.22 | 37.96 | 37.94 | 37.94 | 16.21 |
| Held shapes, geometries and depths | 12 | 63.45 | 53.53 | 52.81 | 52.81 | 13.51 |
| Joint held, slow geometry D | 6 | 10.95 | 106.33 | 97.43 | 96.24 | 26.67 |
| Joint held, fast geometry E | 6 | 115.95 | 0.72 | 8.18 | 9.38 | 0.35 |

All entries are MAE in L/s. The aggregated joint result is a within-design comparison, not a reason to choose a deployment model. Joint worst absolute error for geometry-scaled memory was 27.40 L/s, versus 159.73 for shared memory and 170.63 for calibrated peak. Because rain depths also change in every held stratum, the contrast between strata does not isolate the causal effect of changing shape or geometry.

## Conservation is not storage accuracy

The memory models balance gross inflow against cumulative outflow plus what remains after the three-hour dry tail. That identity does not make the storage trajectory correct. On the joint-held slow geometry, SWMM reported **16.24–19.32 m³** still stored on the catchment at the four-hour cutoff; the scaled-memory surrogate retained **less than 0.001 m³** in each of those six cases. It discharged that water too quickly despite improving peak error against the main controls. This is a reason to compare a nonlinear, slow-draining recession model before making any decision claim. An early helper incorrectly required near-complete emptying at four hours; it was replaced with a check of printed mass balance including SWMM's final storage, with a floating-point allowance at the printed rounding boundary. The original ≤1% runoff continuity gate and the peak estimand were unchanged. Maximum absolute reported runoff continuity error was 0.026%.

## Replay

Build the exact parent EPA SWMM 5.2.4 executable and copy the parent `experiment.py` from its pinned tree. Python and Node, no extra packages:

```sh
sha256sum -c SHA256SUMS
OMP_NUM_THREADS=1 python experiment.py /path/to/runswmm /path/to/parent/experiment.py clean-models > replay.json
cmp RESULTS.json replay.json
node verify.mjs clean-models replay.json
```

Both compiled binaries reproduced the ledger byte-for-byte. The separate JavaScript convolution checks all 102 INP/RPT pairs and 918 predictions or volume quantities, plus split membership, parameter selection and error tables. Changing one prediction by 1 L/s is rejected. This verifies the experiment arithmetic and replay, not the physics by an independent solver. No hazard model was promoted to field use; the fixed review archive, frozen Track A and 143 FY2025 outcomes are untouched.
