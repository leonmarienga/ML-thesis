# Historical funding upper limits: aggregate coverage hides tail misses

**Finding:** All four upper-limit methods missed all nine FY2020–24 declarations with historical obligations at or above USD 50M. This coexisted with 90.6–91.9% individual declaration coverage over the 308 evaluated declarations. A nominal 90% archive-wide result does not justify describing the upper limit as reliable for rare, costly disasters.

## Design

The [locked protocol](PROTOCOL.md) uses the same archived metadata point predictions for all arms, from [pinned source](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/research/follow_up/results/rare_event/tail_point_predictions.csv), Git blob 5ad57025f591f9be62a80d6cd70220e7c2007759. Only earlier FY2019–24 predictions and archived outcomes calibrate each FY2020–24 held year. Drop calibration records sharing an episode ID with that held year. Compute a single upper residual quantile, either from declaration rows or episode maxima. Use positive scaling by point estimate plus USD 1M for the specified proportional comparison, without altering the point forecast. Pooled episode-year counts describe all declarations covered within each held episode in its own year; do not read 276 as verified independent physical events. There were at least 55 calibration episode IDs and no infinite upper limits at this rank.

| Residual quantile | Individual declarations covered | Episode-years all covered | ≥$50M covered | Median upper limit |
| --- | ---: | ---: | ---: | ---: |
| Declaration, dollar | 280/308 | 252/276 | 0/9 | $3.294M |
| Declaration, scaled | 280/308 | 251/276 | 0/9 | $2.734M |
| Episode maximum, dollar | 283/308 | 255/276 | 0/9 | $3.294M |
| Episode maximum, scaled | 279/308 | 250/276 | 0/9 | $2.736M |

Changing the unit did not uniformly raise realized coverage: the episode-dollar arm gained three reached declarations, all in FY2024, whereas the scaled episode arm lost one relative to its row-based match. Smaller median upper bounds are not a reason to favor a method with no observed support in the costly tail. No adjustment was selected after scoring. The tested outcomes were already reused in earlier research; accounting vintages and availability at the later decisions are not authenticated. Thus no exchangeability, prospective, model-improvement, conditional, or humanitarian-need claim. Preserve the frozen Track A and FY2025 embargo. For future validation, reserve independent comparable episodes and obtain signed, time-stamped label editions; do not expose narrow historical bounds as safe caps for catastrophic amounts.

Replay with the exact pinned file under the hash in INPUT.sha256: `python score.py /path/to/tail_point_predictions.csv | cmp RESULTS.csv -`. The independent standard-library rational verifier `python verify.py /path/to/tail_point_predictions.csv` confirmed every count and median of the 24 summaries to reported cents. No models retrained or new historical outcomes admitted.
