# RQ3: a stable sensor error rate does not guarantee stable calibration strata

**Exact fictional experiment, not a forecast.** The [protocol](PROTOCOL.md) was checkpointed before scoring at `c5ea0ca7a7aada72b86d48db77b312afde231bcf`. This study isolates proxy validity and decision-time support rather than repeated records within episodes. Each independent episode has one residual, ordinary uniform [0,1] or severe uniform [2,3]; the law within true severity stays fixed. The historical severe share is 10%. A predecision classification proxy can be exact or noisy, with documented fictional error rates. No outcome information enters the choice of stratum.

## Nine calibration episodes flagged by the proxy: full issuance

| Deployment (same 19 low + 9 high calibration episode counts) | Pooled overall / severe coverage | Stratified overall / severe coverage | Mean issued padding, pooled / stratified |
| --- | ---: | ---: | ---: |
| Accurate proxy, 10% severe | 98.00% / 80.00% | 90.00% / 90.00% | 2.800 / 1.100 |
| Accurate proxy, 50% severe | 90.00% / 80.00% | 90.00% / 90.00% | 2.800 / 1.900 |
| Noisy proxy, 10% severe | 96.13% / 61.81% | 90.00% / 72.09% | 2.602 / 1.275 |
| Same noisy proxy, 50% severe | 80.87% / 61.81% | 82.04% / 72.09% | 2.602 / 1.869 |
| Degraded proxy, 50% severe | 80.87% / 61.81% | 70.15% / 48.32% | 2.602 / 1.591 |

The exact proxy defines stable residual distributions by stratum, so moving the severe share leaves the two conditional 90% results unchanged. That is not true for the noisy proxy: at 10% false positives and 10% false negatives, the severe share among flagged episodes changes from 1/2 to 9/10 when overall prevalence changes from 10% to 50%. Among episodes not flagged it changes from 1/82 to 1/10. Thus the response law changes at the same observed proxy value even though its error rates and the true-stratum residual laws do not change. With a higher false-negative rate (40%), severe episodes are more often assigned to the narrower low-proxy interval. The pooled comparison ignores the sensor entirely, so it does not respond to this particular degradation. Its calibration roster was deliberately stratified: its coverage is measured here, not asserted by standard exchangeability.

This separates shift in the observed covariate distribution from shift in the response conditional on that covariate. It is not an implementation of the weighted calibration procedure in [Tibshirani et al. (2019)](https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html).

## Four calibration episodes flagged by the proxy: fallback is not a certificate

With four scores, the nominal 90% finite-sample rank is five, so the high-proxy lane cannot issue a finite bound by itself. For the shifted population with an exact proxy, abstention issues for **50%** of episodes and covers **90% of those issued**. The joint share receiving a finite bound that covers the outcome is **45%**; no severe episode receives a finite bound, and severe issued-only coverage is undefined. The pooled fallback issues for everyone, but overall coverage is **75%** and severe coverage is **60%**. Pure pooling covers 80% overall with more average padding (2.600 versus 1.750). Neither fallback nor abstention supplies a demonstrated 90% policy for the entire population.

With the noisy proxy and the shifted mix, the sparse stratifier still issues for 50% overall but also issues for 10% of the severe episodes; **only 0.76% of those issued severe bounds cover**. The all-episode issued-and-covered probability is 41.03%. Fallback issues all and covers 60.67% overall and 29.48% severe. Those values are intentionally constructed consequences of the fixed distributions, not empirical rates for a real sensor, a warning threshold recommendation, or confidence intervals.

## Reproduce and use correctly

```sh
sha256sum -c SHA256SUMS
python -I -S run.py | cmp - RESULTS.json
python -I -S verify.py RESULTS.json | cmp - CHECK.json
```

The runner integrates over latent calibration counts and conditional order-statistic means with exact arithmetic. The checker independently integrates Bernoulli rank CDF polynomials and verifies all 30 method/scenario cells (240 rational or undefined metrics), including exact-proxy and no-finite-rank controls. Two clean standard-library runs produce identical results. In an interface, keep *issued*, *abstained*, and *issued with unvalidated pooled fallback* distinct. Do not advertise nominal coverage as severe-population performance. Any real recalibration still requires independently supported, time-valid strata plus deployment monitoring and an explicit fallback policy. No historical labels, FY2025 outcomes, model promotions, real-warning effects or changes to the sealed review package.
