# Reserving inventory can improve later fairness while cutting immediate aid

**Implemented, executed and independently checked.** This is a causal sensitivity analysis using the [two-packet fictional tabletop](../../followup_20261128/rq5_independent_ai/REPORT.md). The planner knows current routes and stock, but not the future realized route condition. It tests the reservation policy missing from the prior myopic-versus-future-informed benchmark. The [fixed protocol](PROTOCOL.md) supplies the three alternative future access distributions and three current-service weights. No distribution is estimated from incident data.

Each policy chooses the integer first shipment; all then use the same current-only second-packet rule. Utility is first minimum zone coverage weighted by a declared priority, plus second minimum zone coverage. Controls are myopic, nominal expectation, nominal with the myopic first minimum imposed as a floor, and worst-case expectation over the specified three distributions. All policies rank tie cases explicitly; no future state is used to choose the first shipment. Compare mean utility across the same 12 initial stock/access contexts.

| Current priority | Reservation rule | Open-heavy Δ | Equal Δ | Closed-heavy Δ | First minimum worse (of 12) | First useful volume worse (of 12) |
|---:|---|---:|---:|---:|---:|---:|
| 1/2 | Nominal | +5/18 | +37/288 | −5/144 | 8 | 11 |
| 1 | Nominal | +5/32 | +1/12 | +1/96 | 2 | 6 |
| 2 | Nominal | +37/288 | +13/144 | +13/288 | 0 | 5 |
| Each of 1/2, 1, 2 | Protected and robust (same actions in this grid) | +37/288 | +13/144 | +13/288 | 0 | 5 |

An average advantage can conceal losses. At equal current priority the nominal rule loses to myopic under the closure-heavy distribution in two contexts, even though its mean is positive. At half current priority the closure-heavy mean turns negative and five contexts lose. The protected and robust rules give higher expected utility than myopic in five contexts and tie in seven under each declared distribution; their equivalence is particular to this fixture. These are constructed utilities, not measured humanitarian outcomes.

**A minimum-service floor alone does not protect immediate relief volume.** With four stock units and the second current route closed, the minimum is zero regardless of dispatch. Myopic sends two to the reachable zone. Both protected and robust policies send none and save four; this raises later fairness utility for some future states while explicitly withholding two immediately deliverable units. Even when the first minimum is positive, there can be a volume tradeoff: stock six with half arrival changes (2,2) to (1,2) at equal priority, keeping current minimum 1/2 but reducing immediate received amount from 3 to 2. Report immediate useful deliveries separately and consider an explicit immediate-volume guard before any operational proposal. The current weights, no-replenishment horizon and assumption that second-stage access is learned exactly are not validated.

## Replay

The [ledger](outcomes.csv) records 144 first decisions and 432 distribution-specific utilities. A separate integer-interval enumeration reproduces every plan, balance, second-stage minimum and expected utility without importing the optimizer or scorer. The main program pins the exact prior rollout and unchanged common scorer. An isolated copy regenerates byte-identical results.

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py ../../followup_20261128/rq5_common_score/score_dispatch.py \
  ../../followup_20261128/rq5_independent_ai/rollout.py | cmp - outcomes.csv
python -B -I -S verify.py outcomes.csv | cmp - CHECK.txt
```

No promotion, no human study, no field allocation intervention, no access to protected funding outcomes and no change to frozen Track A.
