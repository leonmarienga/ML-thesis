# RQ3: A simulation-informed rare-event prior can hurt even when it reduces variance

**Finding.** A fixed prior centered at a fictional 5% event rate reduced expected Brier loss when the target rate was also 5%, but increased loss in three of the six predefined settings. Limiting the source prior's weight reduced that downside in this fixture: it improved on the weak reference in five settings and still lost when a 0.5% target rate was estimated from 60 episodes. This is an exact result for declared assumptions, not an empirical model-selection criterion.

## Design and exact comparison

Each fictional episode has one binary outcome. For a fixed true target rate p, the training count S follows Binomial(n,p), and the separate future outcome Y follows Bernoulli(p) independently. Forecast probabilities use q=(S+a)/(n+a+b), from a weak Jeffreys Beta(½,½) reference, a fixed 5% simulation prior Beta(2,38), or the same weak reference augmented by no more than five 5%-centered pseudo-episodes. The bounded arm uses 2.5 extra pseudo-episodes at n=10 and five at n=60, without selecting on target outcomes. The source rate and weights are assumptions, not fitted simulators.

Table values are exact expectations displayed to six decimals. The candidate columns give absolute Brier change versus the weak reference; negative is better.

| True target rate | Target episodes | Weak expected Brier | Fixed source change | Bounded source change |
| --- | ---: | ---: | ---: | ---: |
| 0.5% (lower) | 10 | 0.007411 | −0.001120 | −0.000138 |
| 0.5% (lower) | 60 | 0.005121 | +0.000208 | +0.000041 |
| 5% (matched) | 10 | 0.053099 | −0.005409 | −0.001882 |
| 5% (matched) | 60 | 0.048320 | −0.000535 | −0.000120 |
| 20% (higher) | 10 | 0.173967 | +0.001073 | −0.005157 |
| 20% (higher) | 60 | 0.162604 | +0.001956 | −0.000354 |

The expected future Brier separates irreducible loss p(1−p), probability estimator variance np(1−p)/(n+a+b)² and squared bias ((a−p(a+b))/(n+a+b))². At the 20% target rate with 10 episodes, the fixed prior's mean forecast was 8%, 12 percentage points too low. At 0.5% and 60 episodes the source misspecification was in the opposite direction: the fixed prior's mean forecast was 2.30% versus 1.31% for the weak reference and 1.59% for the bounded arm. The variance reduction did not offset that bias for either source arm. The bounded arm is not an adaptive conflict detector or a guarantee; it also gives up some benefit under the matched source. A “large enough” real benchmark or optimal cap cannot be inferred from these selected design cells.

## Scope and reproducibility

The calculation refers only to an iid Bernoulli fixture. There are no authentic episodes, actual FEMA outcomes, monetary predictions, tuned thresholds, or physical/synthetic observations used as transferred labels. Expected Brier averages all possible training samples and a future outcome under the exact assumed rate; it is not a confidence interval, observed calibration curve or proof of generalization under temporal or episode-level shift.

Run locally with Python 3.12 and flock:

    sha256sum -c SHA256SUMS
    temp=$(mktemp -d)
    ./replay.sh "$temp/rebuilt"
    diff -r evidence "$temp/rebuilt"

The main enumerator sums over all training counts and both future outcomes using exact rational arithmetic. A separate verifier uses the closed-form bias and variance decomposition and independently checks all 648 count-specific entries by binomial probability recursion. It does not import the enumerator. The posted exact fraction and 12-decimal display columns are both verified.
