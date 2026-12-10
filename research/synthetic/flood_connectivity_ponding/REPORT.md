# Synthetic flood transfer: connectivity does not account for independent ponding

In a locked fictional terrain, a probabilistic model combining river connectivity and local ponding has lower expected Brier loss than either deterministic baseline under all three dependency regimes. However, at the registered 0.5 threshold it raises exactly the same alerts as the closed-gate connectivity model. Its improvement in probability scoring produces **no improvement in warning decisions** at that cutoff.

| Joint behavior of gate opening and ponding | Elevation-only Brier | Closed connectivity Brier | Fixed independent-union Brier | Expected wet cells missed per map: elevation / both other arms |
| --- | ---: | ---: | ---: | ---: |
| Never coincide | 1/4 | 1/4 | 77/576 | 1/6 / 3/2 |
| Independent | 5/18 | 2/9 | 25/192 | 1/6 / 4/3 |
| Always coincide when they occur | 13/36 | 5/36 | 23/192 | 1/6 / 5/6 |

Both mechanisms have marginal probability 1/4 in every regime. At stage 2, the critical cell (row 1, column 3, zero-based) can flood from either process. The frozen independent model assigns 7/16, whereas its true probability in the fixture varies from 1/4 to 1/2 as the dependence varies. The critical cell reaches the nominal warning threshold in the opposed regime but the frozen model remains below it. The resulting interval is a structural sensitivity range, not a calibrated predictive interval. Lower Brier loss in the coincident regime than under independence does not imply better calibration: the laws change the underlying wet-state probabilities, so loss includes different irreducible uncertainty. Compare arms within a regime.

The elevation-only rule misses fewer wet cells but averages 4/3 to 2 false wet flags per map. Both other point rules have zero false wet flags at the fixed threshold and more misses. These are expectations on six equal-weight cells, not operational alert or population effects. The fixture omits velocity, wave timing, backflow, drainage and actual geometric uncertainty. It supports checking whether a future observed benchmark distinguishes connected fluvial inundation from local ponding, and separately choosing a warning action through an explicit error-cost or review policy. It does not validate terrain-derived warning thresholds or actual flood service outcomes.

Reproduce with `python -I -B run.py && python -I -B verify.py && sha256sum -c SHA256SUMS`. The independent checker uses the analytic gate-pass condition rather than flood fill, expands 864 weighted state replicas and recomputes all 27 aggregate metrics. It verifies both mechanism marginals and all 18 stage-cell keys. Two runs matched the same CSV digests. The [protocol was locked before scoring](https://github.com/leonmarienga/ML-thesis/commit/417523c417dc4a5c4007dc3d17abb30af47d6db8). No historical obligations, FY2025 outcomes or frozen Track A artifacts were read or modified in the experiment.
