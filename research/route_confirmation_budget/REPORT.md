# Route confirmation with one check per round

In this fully specified fictional decision problem, targeting one check to the route with the highest nominal expected decision value reduced missed opportunities enough to offset more false dispatches. **When the check's actual sensitivity and specificity dropped from 0.90 to 0.65 without the controller knowing, the targeted check was worse than no check.** The best checking arm still targeted by nominal decision value, but forcing a check did not guarantee a benefit.

The [protocol](PROTOCOL.md) was saved before computation at `3b1e104c2617ed241391c3e164c730493828df55`. Four policies faced the same 20 equally weighted triples of fictional notice profiles in each of three regimes. Every checking policy used exactly one immediate check and deployed the same decision rule, dispatch only when the modeled open probability exceeds 0.75. Only the route selection varied. False dispatch costs three units; one missed eligible dispatch costs one. The reported loss includes no separate verification cost.

| Evaluation regime | Policy | Expected false dispatches | Expected missed eligible slots | Expected loss per round |
| --- | --- | ---: | ---: | ---: |
| Nominal | No check | 0.0250 | 0.9400 | 1.0150 |
| Nominal | Random check | 0.0405 | 0.7128 | 0.8343 |
| Nominal | Oldest notice | 0.0368 | 0.8662 | 0.9766 |
| Nominal | Highest nominal decision value | 0.0603 | 0.4277 | 0.6086 |
| Degraded check | No check | 0.0250 | 0.9400 | 1.0150 |
| Degraded check | Random check | 0.1001 | 0.8199 | 1.1202 |
| Degraded check | Oldest notice | 0.0663 | 0.8867 | 1.0856 |
| Degraded check | Highest nominal decision value | 0.1548 | 0.5832 | 1.0476 |
| Overconfident notices | No check | 0.1000 | 0.6000 | 0.9000 |
| Overconfident notices | Random check | 0.1005 | 0.4378 | 0.7393 |
| Overconfident notices | Oldest notice | 0.1148 | 0.5532 | 0.8976 |
| Overconfident notices | Highest nominal decision value | 0.1428 | 0.2152 | 0.6436 |

The nominal ranking is a check of the decision calculation under its own assumptions, not a field finding. In the degraded regime the targeted arm's loss rose by 0.0326 relative to no check even though it missed fewer opportunities, because false dispatches increased from 0.0250 to 0.1548 per round. The specified notice-prior shift did not cause that reversal. A truth oracle has zero modeled loss by definition and is not feasible. These are expected counts averaged across synthetic rounds, not trucks, observed delivery, test accuracy in the field, or evidence for a universal threshold. No profile frequencies, observation costs, actual correlation, geography or human behavior were estimated. Do not use the simulated probabilities to update a real route.

The scorer marginalizes independent routes; a separate implementation exhaustively enumerated the eight joint truth vectors and the selected observation for every policy decision. Exact fractions agree for all 240 rows, including selections, endpoints and summary means. Two runs produced identical JSON, and an intentionally altered false-dispatch cell was rejected. An initial syntax error in the scorer was fixed before any successful evaluation; the protocol was unmodified.

```bash
python -I -S score.py > /tmp/route-confirmation.json
gzip -dc results.json.gz | cmp - /tmp/route-confirmation.json
python -I -S verify.py /tmp/route-confirmation.json | cmp - verification.json
sha256sum -c SHA256SUMS
```

The modeled follow-up question is whether a predeclared abstention policy can preserve gains with uncertain check quality and nonzero delay. It would be a new synthetic study. Actual use would instead require independently verified route states, timestamped confirmations, and a cost model agreed with operators. No funding results, frozen Track A, or embargoed FY2025 outcomes changed.
