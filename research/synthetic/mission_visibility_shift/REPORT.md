# Count-only forecasts can learn the observation policy

In this fictional example, every disaster episode has exactly three genuine missions. The observed count still forecasts a binary outcome under the training observation policy because high-outcome episodes are more likely to have each mission published. An exact, unchanged count-only posterior beats a constant 50% prior in that setting, but all three changes to visibility erase the gain, even though underlying outcomes and true mission counts are unchanged.

| Test visibility: class 0 / class 1 | Brier loss, fixed count posterior | Change from 0.2500 constant | Maximum posterior error |
| --- | ---: | ---: | ---: |
| Unchanged: 25% / 75% | 0.1205 | −0.1295 | 0.0000 |
| Neutral: 50% / 50% | 0.3508 | +0.1008 | 0.4643 |
| Reversed: 75% / 25% | 0.6384 | +0.3884 | 0.9286 |
| Uniformly thinned: 12.5% / 37.5% | 0.2672 | +0.0172 | 0.3548 |

The frozen predictions for observing counts 0–3 are exactly 1/28, 1/4, 3/4, and 27/28. The thinned policy preserves a 3:1 visibility ratio and directional association but moves the conditional risks, so even uniform relative thinning can degrade this fixed forecast. These losses are expected values under the stated synthetic laws, not sample estimates or confidence intervals. The class dependence is stipulated; this is not a calibrated representation of any agency, law or dataset.

In a later real study, a count known at decision time is not automatically outcome leakage: it may be informative in the collection regime being evaluated. Still, approval, publication and receipt processes can change who is observed. Compare a no-count control under verified publication vintages, track unknown versus zero, test transport to different collection regimes if supported, and avoid interpreting the count as causal need or completed work. The [authentic Helene audit](../../funding_rl/helene_mission_visibility/REPORT.md) documents why a retrospective status date is not enough for the proposed day-1/7/30 update. No actual assignments, funding labels, candidate training outcomes, or reserved FY2025 records were accessed.

Run `python -I -B run.py && python -I -B verify.py`. The runner uses binomial masses; the checker explicitly enumerates 4,096 episode-policy outcomes and recomputes every row using exact arithmetic. Two runs wrote identical CSV bytes. No model promoted.
