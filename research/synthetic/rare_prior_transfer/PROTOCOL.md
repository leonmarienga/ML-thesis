# RQ3 frozen protocol: fictional rare-event prior transfer

Lock before execution. Test precision–bias trade-offs when simulation supplies a narrow prior but the target event rate may differ. This is a fixed mathematical fixture, with one fictional binary outcome per independent episode. No real records, synthetic dollar labels, FEMA endpoints, operational calibration, protected data or experiments rerun.

The source simulator is represented only by a declared binary rate p0 = 1/20 (5%); no likelihood or source fit is estimated from synthetic draws. Evaluate exactly six cells: target event rate p = 1/200 (0.5%, lower), 1/20 (5%, matched), or 1/5 (20%, higher), crossed with n = 10 scarce or n = 60 moderately sized target training episodes. Both past and future target episodes are iid Bernoulli(p) within a cell. Training success count S follows Binomial(n,p); future Y is a separate independent Bernoulli(p). The true p is known solely to the exact evaluation, never to the forecasting rule.

For each count S, compare the three frozen posterior predictive probabilities q=(S+a)/(n+a+b):

- Weak reference: Jeffreys Beta(1/2, 1/2), no source input.
- Fixed source: Beta(2, 38), mean p0 and total prior concentration 40.
- Bounded source: start from the weak reference; add source pseudo-counts w*p0 and w*(1−p0), with w=min(5,n/4) independent of observed outcomes. This caps source weight, not the total prior concentration: it is 2.5 extra at n=10 and 5 extra at n=60. It is not a target-adaptive or universally robust technique.

Primary endpoint: exact expected Brier score E[(q−Y)^2], summed over all training counts S and both future outcomes Y, and signed difference versus the weak reference (smaller is better). Also report irreducible p(1−p), excess expected Brier above that oracle benchmark and bias E[q]−p. Oracle is a scoring decomposition only, not a feasible competitor. Retain exact rational values and display decimals; no simulation noise, confidence intervals, tuned weights, log-score gate, independent empirical tests or claims of predictive model promotion. Count positive and negative differences across the six fixed cells without aggregating them into a population-average effect.

Independent verification: use analytical bias/variance under the binomial count and the Brier decomposition, not the enumerated scorer; verify all predictions and per-count contributions, then confirm distinct-process byte identity. A task-local nonblocking lock protects writes.
