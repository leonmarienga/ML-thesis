# Prospective tail coverage: how likely is a prespecified audit to pass?

**Design and mathematical sensitivity only. No historical outcomes, simulation-fitted parameters, real feasibility or revised model.** The [earlier sample-support audit](../episode_support/REPORT.md) reports the first sample size at which a good enough observed result could pass. It does not say how likely a useful result is. The present [locked design](PROTOCOL.md) asks how the probability of passing changes with sample size, multiplicity, and outcome verification.

## Fixed-cohort design

Take one binary success per eligible episode from a **locked** endpoint. Complete coverage can mean all prespecified targets in an episode are in range. For fixed independent, identically distributed episode indicators, test `p ≤ .90` in one direction using the [exact binomial principle](https://www.stat.ethz.ch/R-manual/R-patched/RHOME/library/stats/html/binom.test.html). If `M` is the miss count, reject when `P[Bin(n,.10) ≤ observed M] ≤ alpha`. Use the largest eligible integer miss cutoff; at very small n none exists. The probability of rejection at an assumed true success probability q uses the same cutoff under `Bin(n,1−q)`. This is an exact fixed-n sensitivity, not a sample-size rule for repeatedly testing an accumulating cohort. Predeclare the eligible unit from inputs, not observed dollar band, and neither repeat looks nor reuse training/calibration episodes for confirmation.

| Assumed complete coverage | Power at n=29, alpha=.05 | First n for 80% power, alpha=.05 | First n for 80% power, alpha=.025 | First n for 90% power, alpha=.05 |
| ---: | ---: | ---: | ---: | ---: |
| 95% | 22.59% | 179 | 231 | 239 |
| 97% | 41.34% | 76 | 100 | 103 |
| 99% | 74.72% | 46 | 54 | 46 |

At n=29, only zero misses can reject at .05; there is no rejecting outcome at .025. The alpha=.025 column models two separately reported, prespecified claims with overall false-rejection probability at most .05 by the union bound; the table reports **per-claim**, not simultaneous, power. The exact procedure can have local dips: for q=.97 and alpha=.05, power at 76 is 80.57%, at 77 it is 79.95%. These are the first passing fixed sample sizes, not thresholds guaranteeing the same power at every larger n.

## Missing verification changes the endpoint

For a separate endpoint, count **independently verified and in-range** episodes over a fixed eligible roster. Unknown episodes are unconfirmed; they are not asserted to be model misses. If latent coverage is p and usable verification is c, their intersection q is p×c only under independence within an episode. Without that assumption, the permissible intersection is bounded by max(0,p+c−1) and min(p,c). These bounds concern the modeled verification-sensitive endpoint, not estimation of latent predictive coverage from selected cases.

At assumed p=.97 and c=.95, q=.9215 if independent; it takes 1,096 eligible episodes for first 80% power at .05 (1,402 at .025). Without an assumption on verification dependence, q could be anywhere from .92 to .95, corresponding to first 80% fixed designs from 179 to 1,290 at .05. At c=.92 under independence, q=.8924 lies below the .90 threshold: no fixed sample size can give 80% power for that test, even though the latent coverage was set at .97 by construction. The outcome is different for the upper dependence bound, so this is not a claim that verification failures are random or that a real cohort cannot be assessed.

## Replay and use

Run `python -B -I design.py` using Python 3.12.16. [DESIGNS.csv](DESIGNS.csv) retains all 48 declared designs and negative results. The independent `python -B -I verify.py` uses SciPy 1.17.0 inverse binomial CDF and validates all 4,000 rejection cutoffs and all first-size searches across those designs to recorded precision. `ABOVE_CAP` means the 2,000-episode search did not reach the desired power; `LEVEL_BOUND` means the assumed probability is at/below the null floor, not a search artifact. These calculations have no real sample target, time forecast, or cost estimate. If usable independent evidence is scarce, present uncertainty descriptively or abstain from a confirmed-tail coverage claim. Do not expand plausible sample size by counting duplicate declarations, treating reserves as available outcomes or tuning on the same archived cohort. This does not change the review archive, frozen Track A or the FY2025 outcome reservation.
