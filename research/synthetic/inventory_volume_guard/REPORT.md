# What an immediate-delivery safeguard allows inventory reservation to achieve

**Implemented and independently checked.** The [preceding fictional reserve study](../inventory_reserve/REPORT.md) protected first-packet minimum zone coverage but could still withhold all aid from the reachable zone. This follow-up keeps that minimum at the current-only baseline and limits the reduction in immediate useful delivery to 0, 1/2 or 1 unit. The fourth, uncapped control allows any volume loss consistent with the first minimum. The nominal optimizer uses the open-heavy future distribution; the robust optimizer maximizes the worst expectation over the three declared distributions. Each chooses before the realized future route state, then uses the same second-packet recourse. All results concern the fixed [protocol](PROTOCOL.md), with no estimated event frequencies.

Each row of the table applies to both optimizers at each of the three declared immediate-service weights. Deltas are relative to the myopic plan. Utility is the weighted first-packet minimum zone coverage plus second-packet minimum zone coverage, **not** the number of shipments or people served.

| Maximum allowed immediate volume loss | Changed contexts, of 12 | Mean immediate volume Δ | Worst immediate volume Δ | Mean utility Δ, open-heavy | Equal | Closure-heavy |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1/2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 5 | −5/12 | −1 | +7/72 | +5/72 | +5/144 |
| Uncapped | 5 | −7/12 | −2 | +37/288 | +13/144 | +13/288 |

The one-unit cap and no cap each improve expected utility in five of 12 contexts and tie in seven under every modeled distribution. They never improve second-packet minimum service in the closed future state: it is zero under every policy. The mean is an equal weighting of fictional starting contexts and reflects the finite scenario grid, not an inferential estimate. The nominal and robust actions agree on this grid but are not generally equivalent.

With four units and the second current route closed, myopic delivers two units to the reachable zone; uncapped reserves all four, while the one-unit cap delivers one now and holds three. The half-unit cap matches myopic. With six units and half-arrival on the second current route, the one-unit cap still delivers two rather than three now while leaving the first minimum at 1/2. This is a bounded trade-off, not evidence for adopting a particular cap.

## Why the strict guard is a structural tie

Let the first plan have minimum coverage m, useful delivery v and remaining stock s. The baseline maximizes (m, v, s) lexicographically before deterministic action tie-breaking. Every plan with both m and v at least their baseline values must match them, and cannot leave more stock. Under the test assumptions, the second decision depends on the first plan only through remaining stock; higher stock weakly expands its feasible set. Thus no strictly guarded plan can increase future minimum coverage in any state. Both evaluated objectives can attain the baseline and their tie-break selects it. This argument requires the same current feasible set, baseline priorities and stock-only carryover; it does not rule out gains from replenishment, staging stock by location, or changes in future access.

## Replay

The autonomous candidate and independently written, directly scaled integer enumerator agreed on all 324 decisions and 972 distribution-specific deltas. The uncapped arm matches all 108 earlier comparable actions and absolute utilities, and all 72 zero-cap actions match their baseline. Clean scratch reruns produced byte-identical output and [comparison receipt](CHECK.txt). No scoring weights or source data were fitted, no test-population independence or real-world effectiveness is claimed, and no reserved funding outcomes or frozen artifacts were touched.

From this folder in a clean checkout:

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py ../../followup_20261128/rq5_common_score/score_dispatch.py ../../followup_20261128/rq5_independent_ai/rollout.py | cmp - outcomes.csv
python -B -I -S verify.py outcomes.csv ../inventory_reserve/outcomes.csv | cmp - CHECK.txt
```
