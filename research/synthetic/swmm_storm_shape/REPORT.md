# EPA SWMM: equal storm depths did not imply equal synthetic runoff peaks

A timing-blind average-rainfall proxy gives **66.67 L/s** in six storms with exactly 24 mm over an hour, on the same fictional one-hectare surface. [EPA SWMM 5.2.4](https://github.com/USEPA/Stormwater-Management-Model/tree/7952ca837988b1c32f791812eccc9fd64547e093) simulated subcatchment peaks from **66.66 to 258.03 L/s**. This verifies a controlled physics fixture and rejects that proxy for peak prediction in this fixture. It does not validate a model against observed flooding.

| Prespecified forcing | Input depth (mm) | Fine-grid total runoff (mm) | Peak runoff (L/s, both printed summaries) |
| --- | ---: | ---: | ---: |
| Uniform | 24 | 23.92 | 66.66 |
| Rising ramp | 24 | 23.91 | 121.50 |
| Falling ramp | 24 | 23.92 | 98.46 |
| Early contiguous pulse | 24 | 23.94 | 258.03 |
| Late contiguous pulse | 24 | 23.91 | 258.03 |
| Reserved split pulse, no calibration | 24 | 23.92 | 231.05 |
| No rain | 0 | 0 | 0 |

The two ramps are reversals with the same peak intensity but differ by 23.04 L/s. The split and contiguous pulse cases have equal total and maximum rainfall intensity, yet splitting the pulse reduces the simulated peak by 26.98 L/s. Neither accumulated rainfall nor instantaneous peak intensity alone identifies this quantity. The actual study target here is the modeled **subcatchment runoff peak**, not pipe outflow, inlet water depth, surface inundation or a humanitarian outcome.

## Physical and numerical boundaries

The [locked protocol](PROTOCOL.md) specifies the artificial fully impervious surface, uniform Manning roughness and free-outfall conduit. With no depression storage, evaporation, or modeled infiltration in the fixture, fine-grid totals miss gross rainfall depth by only 0.06–0.09 mm by the four-hour cutoff. Do not infer a real water-balance residual from that controlled case or read it as exactly zero remaining storage. The maximum absolute printed runoff continuity error was 0.064%, and routing continuity error was at most 0.034%. Printed peak values agree across 30 s/5 s and 15 s/1 s wet/routing grids to the report's 0.01 L/s precision; total runoff differs by at most 0.01 mm. All 14 runs had no reported warning or error. Two step pairs do not establish convergence for other geometries, finer time structures, or surcharged networks.

## Reproduce

Use the official [EPA project](https://www.epa.gov/water-research/storm-water-management-model-swmm) and its [v5.2.4 source tarball](https://codeload.github.com/USEPA/Stormwater-Management-Model/tar.gz/refs/tags/v5.2.4), release commit `7952ca837988b1c32f791812eccc9fd64547e093`. Tarball SHA-256: `2671c29306c6e59d94296a0a3f2173dc4e396a3a08ade18ae35dbe111b9af8b8`. The standalone harness uses unmodified official C sources plus GCC 14.2.0 and one thread. See [a fully populated example INP](EXAMPLE_SPLIT_PULSE.inp); no source binary or raw field data is included.

```sh
sha256sum -c SHA256SUMS
bash build_solver.sh /path/to/swmm-v5.2.4.tar.gz "$PWD/runswmm"
OMP_NUM_THREADS=1 python experiment.py ./runswmm clean-output > results-replay.json
cmp RESULTS.json results-replay.json
node verify.mjs clean-output results-replay.json
```

Two separately compiled executables reproduced the aggregates byte-for-byte. The separate JavaScript checker reads every generated INP and RPT pair, checks duration/intensity totals and summary consistency, and rejects a changed peak. It does not solve the dynamics independently. For a next test, use a declared held storm family and changed geometry to compare an explicit response-memory surrogate to simple total/maximum-intensity baselines; do not fit to or repeatedly optimize on these seven fixtures. This run had no empirical outcome or predictive model promotion. The sealed review edition, frozen Track A, and the FY2025 outcome embargo are unchanged.
