# SWMM antecedent wetting changed runoff from the same synthetic storm

In this fictional one-hectare catchment, the same 18 mm probe storm peaked at **30.55 L/s** over initially dry pervious ground. After a separate 20 mm wetting storm ending six hours earlier, the modeled peak was **52.39 L/s** with a one-day Horton drying parameter and **72.44 L/s** with seven days. The matched pervious antecedent-only runs had zero *reported* runoff during the later probe window. The difference is therefore not explained by adding a persisting observed-in-simulator surface hydrograph at probe time. Earlier runoff outside the probe window was not ruled out.

## Matched results

The [locked protocol](PROTOCOL.md) was published at `879d8b844d48c64ce38654679c348e4e0bb8e7ae`. All rows use the same probe, geometry and zero depression storage, and report **one-minute sampled S1 subcatchment flow**, not native solver peaks, pipe discharge or flood elevations. The parent SWMM exercise was completely impervious; this study changes the modeled infiltration and recovery processes. Coarse and fine runs used the same observation window and forcing.

| Surface, drying parameter | No prior rain | 30 min gap | 6 h gap | 24 h gap |
| --- | ---: | ---: | ---: | ---: |
| Pervious, 1 day | 30.55 | 75.94 | 52.39 | 31.80 |
| Pervious, 7 days | 30.55 | 76.83 | 72.44 | 60.50 |
| Impervious control | 95.60 | 97.07 | 95.68 | 95.61 |

Values are fine-grid sampled peaks in L/s. At the six-hour gap, pervious sampled runoff volumes increased from **20.08 m³** without antecedent rain to **52.97 and 101.92 m³** in the two recovery settings. The entirely impervious 30-minute-gap control retained surface runoff at the start of the probe: its antecedent-only sample was **9.16 L/s** and the later-window volume was **16.38 m³** without any probe rain. It is a reminder not to attribute all changes to infiltration or to subtract a separate hypothetical hydrograph in a nonlinear system. Small differences at long gaps in that control were not interpreted as infiltration.

A deterministic prediction that sees only the identical probe and the zero at the first sampled pervious time cannot distinguish these soil histories. The dry-history predictor therefore misses simulated peaks under other histories. Antecedent rain or independent soil observations are possible inputs for a later transfer study; these fixtures do not identify which parameter is correct in the field and cannot establish an error probability, real stormwater skill or humanitarian benefit.

## Verification and replay

The exact [EPA SWMM solver source commit](https://github.com/USEPA/Stormwater-Management-Model/tree/7952ca837988b1c32f791812eccc9fd64547e093) was rebuilt twice from a commit-addressed tarball. Download the matching [commit archive](https://codeload.github.com/USEPA/Stormwater-Management-Model/tar.gz/7952ca837988b1c32f791812eccc9fd64547e093). Use the hash checked by `build_solver.sh`. The runner omits a persistent binary-output path to request the detailed report; the initial binary-output-only attempt emitted no text series and supplied no scores.

```sh
bash build_solver.sh upstream.tgz ./runswmm
OMP_NUM_THREADS=1 python3 -I -B experiment.py ./runswmm trial > replay.json
cmp replay.json RESULTS.json
node verify.cjs trial replay.json
```

Both builds gave identical 48-run ledgers. An independent Node parser checked all forcing histories and reconstructed the sampled peaks and volumes from the detailed text reports. All runs were warning-free; absolute whole-run runoff continuity error was at most 0.01%. The fixed volume window was Jan 3 00:00 to 03:59, 240 samples; it is not complete drainage or whole-run runoff. The two step pairs differed by at most 0.0236 L/s on sampled peaks and 0.06879 m³ on common-window volume. No historical labels, frozen Track A, reserved FY2025 data, or review package were used or changed.
