# RQ3: calibration rows can overstate independent support

A fictional sensitivity test complements the finite-rank and paired-screening planning analyses. It isolates pooled declaration weighting, not a change in the predictive model. The calibrator should use the same statistical unit as its claim: here the event is **all declarations in a new, equally sampled episode covered**, not one randomly drawn declaration covered. Dunn, Wasserman and Ramdas [study conformal prediction under hierarchical sampling](https://doi.org/10.1080/01621459.2022.2060112). The simple episode-maximum contrast here is not a reimplementation of their methods.

The [protocol](PROTOCOL.md) was written before running the calculation (2026-12-02 16:18:10 UTC; SHA-256 69dfab25409394756e99493be08ef494b9ddfeb3239b2de23d6377aee6a1bfd1). In both arms the same fixed binary residual applies to every row in each fictional episode. For a sample with h stress episodes, the pooled row rule selects a zero threshold iff the ceiling rank fits among the ordinary rows; the episode rule applies the same rank using one maximum per calibration episode. This misses exactly when the threshold is zero and the independent test episode is stressed. Therefore unconditional coverage is 1 − p times the binomial probability mass over the zero-threshold states. For the episode rule the exchangeable rank of the fresh episode maximum gives the nominal marginal lower bound (inclusive threshold; ties are conservative), not a guarantee for every observed calibration sample or for every stress episode. Exchangeability is assumed, not established by this exercise.

Selected calculations at fictional p = 0.30:

| Calibration episodes | Ordinary/stress rows per episode | First stress count yielding positive pooled threshold | Pooled coverage | Episode-maximum coverage |
| ---: | :---: | ---: | ---: | ---: |
| 9 | 1 / 1 | 1 | 98.79% | 98.79% |
| 9 | 5 / 1 | 3 | 86.12% | 98.79% |
| 19 | 5 / 5 | 2 | 99.69% | 99.69% |
| 19 | 5 / 1 | 7 | 80.03% | 99.69% |
| 19 | 1 / 5 | 1 | 99.97% | 99.69% |

More rows in ordinary episodes diluted stress and led to coverage below 90% for two pooled-rule settings; when the asymmetry was reversed the rule could become more conservative. In these discrete fixtures rejecting a zero threshold means applying at least one unit of padding, so coverage should not be read as a width or sharpness ranking. The duplicated residuals are intentionally extreme. Rates, cluster sizes and padding units are invented, not estimates from past disasters. No real labels, fitting, held forecasts, FY2025 access or candidate promotion. A future decision-time study must define episode boundaries, distinguish episode-simultaneous from declaration-weighted reporting, and check temporal or hazard drift before attributing any formal guarantee. If a predefined calibration cohort has too few independent comparable episodes, flag the result as unsupported rather than borrowing rows.

Replay with Python 3 standard library: from this directory run `python -I run.py | cmp RESULTS.csv` and `python -I verify.py`. Exact rational arithmetic generated 48 method-scenario rows. The verifier builds the count law by convolution instead of binomial coefficients and sorts the literal replicated scores plus an infinite sentinel; it matched every stored field.
