# Reduced dynamic Test 1: history preserves a disconnected pond

**Result:** one controlled hydraulic benchmark, not field performance. All four prespecified reduced-model runs retained a wet pond after the forcing boundary fell back to 9.7 m. The two representative cells ended near 10.255–10.256 m. In contrast, the earlier memoryless stage-to-extent method necessarily returns to its initial, dry-in-the-pond map. This result checks modeled physical behavior and numerical accounting only.

## Inputs and method

The [Environment Agency Test 1 specification and ensemble discussion](https://assets.publishing.service.gov.uk/media/6033a943d3bf7f721f4b0d49/_SC120002_Benchmarking_2D_hydraulic_models_Report.pdf#page=28) defines a 700 m × 100 m domain and a left boundary rising to 10.35 m, holding, and dropping to 9.7 m. Its expected final pond level is approximately 10.25 m. The [pinned exact archive/geometry check](https://github.com/leonmarienga/ML-thesis/blob/39c365824faa1ded813885d6d7d5bade45d58c39/research/synthetic/ea_hydraulic_benchmark/REPORT.md) supplies stage breakpoints and terrain. Inspection proved that all 50 native rows inside the rectangular domain are exactly identical, so side-to-side flux can be zero in a symmetric **one-dimensional** strip. Width remains 100 m for flux and storage. The output-point convention selects the cell to the east on an exact shared edge; its center is 1 m east at native spacing, 5 m east at 10 m. This is not an interpolated exact-point estimate.

The [locked design](PROTOCOL.md) uses a local-inertial face update motivated by [Bates, Horritt and Fewtrell (2010)](https://doi.org/10.1016/j.jhydrol.2010.03.027), with a positivity limiter and explicitly documented ghost-stage rule. It is not the LISFLOOD-FP code or a full shallow-water model: it omits momentum advection and lateral variation. Uniform Manning n=0.03 and prescribed stage shape were not tuned. Each 20-hour simulated run saves 1,201 minute snapshots. A dry level is missing rather than set to the terrain height; numerical wet reporting uses depth above 1 µm, not a damage or inundation decision threshold.

## Predeclared sensitivity

| Cell width, step size | First saved wet minute, 400/600 m | Level at end of high boundary, 400/600 m | Final pond level, 400/600 m | Final on-domain storage |
| --- | --- | --- | --- | ---: |
| 2 m, 0.4 s | 65 / 103 | 10.3500 / 10.3500 m | 10.25587 / 10.25587 m | 10,245.59 m³ |
| 2 m, 0.2 s | 65 / 103 | 10.3500 / 10.3500 m | 10.25587 / 10.25587 m | 10,245.59 m³ |
| 10 m, 1.0 s | 64 / 105 | 10.35008 / 10.35009 m | 10.25532 / 10.25532 m | 10,221.42 m³ |
| 10 m, 0.5 s | 64 / 105 | 10.35008 / 10.35009 m | 10.25532 / 10.25532 m | 10,221.42 m³ |

Halving step size changed stages by at most 6.59 µm at jointly wet minute marks. Comparing the two primary grids changes maximum jointly wet stage by 0.02387 m at the first point and 0.00661 m at the second, plus 24.17 m³ final storage. Spatial changes include both 10 m terrain averaging and different representative-cell centers; do not label them pure discretization error or demonstrate convergence from only two grids. All runs stayed nonnegative. No outgoing-volume limiter activated in this case. The largest tracked conservation residual across the runs was 4.8e-11 m³ on the tested host, and the independent printed-output balance matched within that same precision. Mass closure is necessary and not accuracy evidence.

The approximately 5–6 mm final level deviation from the written 10.25 m expectation lies within the qualitative range discussed in the provider report. Early wet marks and timing come from this reduced run, not external observation. This study does not score the provider's plotted model trajectories, compare against an independently executed 2D solver, infer actual flooding, or justify hydraulic skill for relief allocation. Retained pond behavior has the correct history dependence in this one symmetric artificial case. Next compare a separate full 2D/analytic wetting–drying benchmark with independently executable reference output; find exact Test 8A inputs before any urban claim.

[Hydrograph for the native 2 m primary run](test1-hydrograph.svg). Lines start only when the representative cells first become wet. The chart distinguishes the prescribed boundary from modeled levels.

## Replay

Download the exact parent `benchmark.zip` according to the pinned archive report. Place it and the parent `geometry.py` in one directory and run `bash replay.sh /path/to/parent` from a new working directory containing these artifacts. The small derived bed identity receipts, all four minute series and summary are included. This run used Debian g++ 14.2.0 with C++17, O2 and no fast-math; printed rounding may vary elsewhere. No FY2025 outcomes, fiscal records or field observations were involved.
