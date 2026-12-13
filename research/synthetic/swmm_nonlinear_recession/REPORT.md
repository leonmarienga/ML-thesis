# A nonlinear recession model reproduced SWMM's retained water in a controlled fixture

Across 18 new held synthetic storms, the nonlinear reduction matched SWMM's peak more closely than the frozen geometry-scaled linear response (MAE **0.109 vs 15.054 L/s**). It also reduced error in surface water remaining at four hours (**0.0185 vs 5.1733 m³**). These improvements verify a **reduction of a shared physical process**, not independent confirmation of either model. No parameter was fitted to these or earlier cases for the nonlinear arm.

## Tested quantity and scope

The [preregistered design](PROTOCOL.md) uses three new one-hour forcing patterns, depths 18/26/34 mm, and two new width/slope/roughness combinations on an artificial, wholly impervious one-hectare surface. It retains the loss-free setup and the [pinned EPA SWMM 5.2.4 build](https://github.com/leonmarienga/ML-thesis/blob/858cf6dedd3d5d45faf98b93b2b8fc8d2b8e0af5/research/synthetic/swmm_storm_shape/REPORT.md). The two linear response models and their reference four-minute timescale are frozen at the [prior study](https://github.com/leonmarienga/ML-thesis/blob/20b3a56191269e6ea1c1a9020035ef8f6b5f9126/research/synthetic/swmm_memory_transfer/REPORT.md).

The reduced equation in SI units is `dh/dt = r - c*h^(5/3)`, with `c = (width/area)*sqrt(slope)/n` and slope expressed as a fraction. It uses fourth-order Runge–Kutta during rainfall and the exact zero-rain solution during recession. The `h^(5/3)` law also appears in the [official SWMM source](https://github.com/USEPA/Stormwater-Management-Model/blob/7952ca837988b1c32f791812eccc9fd64547e093/src/solver/subcatch.c); close agreement for this simple geometry is expected. The target is **overland subcatchment runoff peak and remaining surface storage** in this fixture, not pipe discharge, street flooding, or the Bellinge inlet level. The cutoff is four hours, not complete drainage.

| Arm | Peak MAE (L/s) | Peak maximum error (L/s) | Final storage MAE (m³) | Final storage maximum error (m³) |
| --- | ---: | ---: | ---: | ---: |
| Shared linear response | 69.761 | 145.097 | 5.1733 | 11.0300 |
| Geometry-scaled linear response | 15.054 | 29.736 | 5.1733 | 11.0300 |
| Geometry-based nonlinear response | 0.109 | 0.207 | 0.0185 | 0.0416 |

The new slow-geometry cases show why checking the tail matters: the scaled linear model's mean error in stored water was **10.1533 m³**, versus **0.03475 m³** for the nonlinear reduction. The nonlinear model retained the storage because drainage slows as the modeled water depth falls; conservation alone did not distinguish the two. On the new faster geometry, its peak/storage MAEs were 0.0834 L/s and 0.00223 m³. These exact finite cases do not establish a population estimate or operational benefits. Testing permeable/variable surfaces, depression storage, multiple connected subcatchments, downstream control, and independent measurements remains separate work.

## Replay and precision

Use the pinned parent `runswmm` and parent `experiment.py` from the above storm-shape checkpoint. Run Python 3 and Node, with no extra packages:

```sh
sha256sum -c SHA256SUMS
OMP_NUM_THREADS=1 python experiment.py /path/to/runswmm /path/to/parent/experiment.py replay-models > replay.json
cmp RESULTS.json replay.json
node verify.mjs replay-models replay.json
```

The smaller nonlinear timesteps changed the maximum peak by less than 0.000001 L/s and final storage by less than 0.000001 m³ in these cases. The largest reported SWMM runoff continuity error was 0.041% in absolute value. Two exact SWMM-build replays matched; JavaScript checks each generated input and report and independently integrates wet steps using midpoint rather than RK4, confirming 162 model outputs. This verifies numerical consistency, not a second physical solver. The review package, historical frozen benchmark, and all embargoed FY2025 outcomes are unchanged.
