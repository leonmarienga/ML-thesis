# RQ4: Fixed route probabilities do not fix equitable service

A two-zone fictional dispatch separates marginal route availability from *joint* arrival. With each contingent route open 72% of the time, changing the coupling alone moves expected least-zone coverage for the five-plus-five plan from **22.0% to 36.0%**, while expected total coverage stays **36.0%**. Choosing a plan by worst expected least-zone coverage rather than by independence changes the plan in one of four locked marginal settings.

## Evidence and setup

The [locked protocol](PROTOCOL.md) specifies the feasible set, tie rule and all four marginal settings (pre-run SHA-256 `20a37c36d94dc36a368c2ce93a3c5a42dae323d4e582f14446a88ada4c720ecc`). A plan is committed before route observations. With route-open marginals p and r, the four scenario weights are 1−p−r+q, p−q, r−q and q, where q is the probability both contingent routes are open. Nonnegative weights require max(0,p+r−1) ≤ q ≤ min(p,r). For a fixed dispatch, service in each of the four states is fixed, so scores formed by weighted expectations are affine in q. The worst expected score over this interval is an endpoint score. In particular, expected total service depends only on the marginals; expectation of the within-state minimum generally does not.

## Results

Expected least-zone coverage below is for evaluated couplings, not a per-dispatch guarantee. Triples use lower joint availability / independence / upper joint availability. Coverage is a percentage of the prescribed need denominator.

| Marginal route-open probabilities | Independence plan: mean least-zone coverage | Ambiguity-aware plan: mean least-zone coverage | Plan changes? |
| --- | ---: | ---: | --- |
| 60%, 60% | 22.0 / 23.6 / 26.0 | 22.0 / 23.6 / 26.0 | No |
| 72%, 72% | 22.0 / 25.92 / 36.0 | 24.4 / 25.184 / 27.2 | Yes |
| 80%, 80% | 30.0 / 32.0 / 40.0 | 30.0 / 32.0 / 40.0 | No |
| 80%, 60% | 24.0 / 25.6 / 28.0 | 24.0 / 25.6 / 28.0 | No |

At 72%/72%, the independence plan ships five contingent units to each zone; the ambiguity-aware plan sends two protected and one contingent unit to each. Comparing those two plans, the first has a larger expected minimum when q exceeds 0.5 and ties at 0.5. The protected plan increases the worst expected minimum by **2.4 percentage points**, gives up **0.736 points** if routes are in fact independent, and reduces expected total coverage by **8.8 points** at every coupling. It eliminates zero service to either zone in this fixture but makes it impossible for both zones to reach half their needs; for the all-contingent plan the chance of both reaching half ranges from 44% to 72%. The protected plan's worst *realized* least-zone coverage is 20%, not the 24.4% worst *expected* value. The optimization did not target either service threshold.

## Replay and interpretation

From this directory run:

```sh
python -I -B run.py > /tmp/route-dependence.csv
cmp /tmp/route-dependence.csv results.csv
python -I -B check.py results.csv
```

The output was byte-identical on rerun. A separate integer-accounting implementation checked 276 feasible dispatch plans in each setting, 187,404 plan/coupling grid cells, and all 24 selected result rows. An initial handwritten checker count was corrected from 231 to 276: there are 66, 90, 84, 30 and 6 plans for total protected commitments of 0 through 4, respectively. The set, objective and results were not changed.

The choice of objectives changes which outcome improves. This is a counterexample to treating independent route estimates as an innocuous default for an equity metric, not estimated benefits from using a specific alternative route, a general preference for protected delivery, or evidence that any real network has one of these couplings. The trial assumes guaranteed protected arrival, known exact marginal probabilities, fixed needs and a one-stage dispatch. Real shared bridge, weather and policy dependencies require separate decision-time evidence. No inference about aid delivered, FEMA funding, or human effects is made. This result is supplemental to the current review edition.
