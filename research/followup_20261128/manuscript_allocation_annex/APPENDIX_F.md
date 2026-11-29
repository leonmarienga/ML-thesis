## Appendix F Incomplete requests and simulated minimum service

### F.1 Matched request-undercount stress test

The [matched test](https://github.com/leonmarienga/ML-thesis/tree/5bfb52550c8264cc1e1fc4229f1d0c5813070e0a/research/followup_20261128/request_undercount) held the 48 two-stage synthetic worlds and the ten tested policy/floor settings fixed. Uniform and access-concentrated loss removed the same volume at each stage and in planning branches. The latter assigns more missing requests to lower-capacity routes. The optimizer used masked requests; only the evaluator knew underlying need. Initial stock, transport and loss constraints did not change. The no-undercount control matched all 480 frozen world-policy scores on six outputs. No zone with positive need was closed for every relevant stage.

**Table T15.** Unchanged max-min objective without an added floor constraint, 48 matched synthetic worlds; entries average the world-level ratios.

| Reporting assumption | Underlying overall | Underlying high-vulnerability | Underlying least-served | Reported least-served |
| --- | ---: | ---: | ---: | ---: |
| Full reporting | 48.14% | 48.41% | 40.30% | 40.30% |
| 25% uniform loss | 45.25% | 45.61% | 38.21% | 50.95% |
| 25% access-concentrated loss | 45.48% | 41.70% | 25.39% | 51.30% |

At 25% loss, access-concentrated relative to uniform loss reduced the underlying least-served share by 12.82 percentage points (descriptive paired scenario-bootstrap 95% interval -15.35 to -10.33), even though the reported least-served share rose 0.35 points. The latter uses only the visible requests. At loss levels of 10%, 25% and 40%, respectively, 37, 108, 253 of 2,160 within-world policy pairs reversed their ordering between denominators. The pairs share worlds and are not independent trials. This tests a simulated missingness pattern, not a real reporting mechanism or a new cohort of disasters.

### F.2 When an explicit ceiling supplies a sharp bound

The [separate single-stage fixture](https://github.com/leonmarienga/ML-thesis/tree/5808624be458cc2d85c4754a516fce30312bb1d7/research/followup_20261128/completeness_bounds) made no use of the preceding worlds. Suppose positive reports R_i undercount true need D_i and an external ceiling U_i is credible for every zone. For feasible dispatch x and the modeled potential service fraction min(1, x_i / D_i), evaluation at U gives the sharp lower floor and evaluation at R the sharp upper floor over the product set R_i ≤ D_i ≤ U_i. Each ratio decreases as need increases, and both corners are allowed. If any zone can have arbitrarily large need, a finite dispatch gives a floor with infimum zero. This statement assumes no unmodeled delivery loss and is not a lower bound on actual relief delivered.

**Table T16.** Mean modeled least-served shares in 300 independently generated three-zone synthetic worlds. Both policies see the same dispatch constraints; the ceiling-aware policy maximizes the worst covered fraction under the declared ceilings. The two fixed dispatches per world are evaluated in all three regimes. Counts are per world, not people.

| Hidden need regime | Report-only policy | Ceiling-aware policy | Difference (pp) | Better / tied / worse | Lower endpoint failures, A / B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Valid, random interior | 31.08% | 33.48% | +2.41 | 119 / 132 / 49 | 0 / 0 |
| Valid, all ceilings reached | 22.77% | 28.45% | +5.68 | 198 / 102 / 0 | 0 / 0 |
| Extra need, bound may be exceeded | 26.01% | 30.39% | +4.38 | 161 / 116 / 23 | 89 / 79 |

The worst-case result is partly by construction and is not independent support for field use. The ceiling-aware policy attempted 15 certifications of a 50% service floor and two were false in the extra-hidden-need arm. The added need exceeded a ceiling in 103 of 300 worlds; not all such worlds had an incorrect lower floor because another zone could still set the minimum. A real system without independently supported ceilings and actual delivery verification should not certify a positive service floor. The [offline companion](https://github.com/leonmarienga/ML-thesis/tree/82289b54414564adc0fafc9d194db7c5b3360494/research/followup_20261128/undercount_viewer) shows both denominators without estimating missing requests from user data. Browser-based interaction and exposure in Chromium's accessibility tree do not establish spoken screen-reader behavior, user-study results or field effectiveness.
