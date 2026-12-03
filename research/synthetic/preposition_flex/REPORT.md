# RQ4: prepositioning with flexible dispatch and a common hub outage

This fictional two-stage exercise separates the stock placement chosen **before** demand and route state from redispatch **after** both are observed. Unlike static dependence and route-check fixtures, it allocates inventory between one shared hub and two zone-specific depots and recomputes feasible deliveries for each state. It does not infer real closure probabilities, inventory requirements or policy benefits.

The [fixed protocol](PROTOCOL.md) was written before execution (2026-12-03 00:09:47 UTC, SHA-256 `6aa4a9bc6d0ac152baecef9a471077cb5cd56e5126a112611f977b68101ed41f`). Eight indivisible kits are placed in West, East and hub stock. Demand is either (8,2) or (2,8) with equal probability; independent of demand, both hub routes close together with probability q. Local depots can serve only their own zone and are never disabled. At dispatch, all relevant state is known by assumption; hub shipments share its stock and only count up to remaining demand. Every recourse decision maximizes least-zone coverage first and total kits second.

| Hub closure probability | Expected-coverage placement W/E/hub | Expected least-zone coverage | Worst supported coverage | Worst-case-coverage placement W/E/hub | Its worst coverage |
| ---: | :--- | ---: | ---: | :--- | ---: |
| 0 | 0/0/8 | 75% | 75% | 0/0/8 | 75% |
| 20% | 2/2/4 | 65% | 25% | 4/4/0 | 50% |
| 40% | 2/2/4 | 55% | 25% | 4/4/0 | 50% |
| 60% | 2/6/0 | 50% | 25% | 4/4/0 | 50% |
| 100% | 2/6/0 | 50% | 25% | 4/4/0 | 50% |

At 20%, mixed stock serves 7.2 expected kits, compared with six for equal local stocking. But equal local stocking guarantees at least 50% of each zone's demand in every supported state, whereas mixed stock can leave the high-demand zone at 25% during a hub outage. All-center stock serves nothing in a closed state. When closure has zero probability it is excluded from the support; that is why the robust all-center result at q=0 does not carry over to positive q. At q=60% and 100%, the published expected-objective tie-break selects 2/6 asymmetric stock even though equal 4/4 attains the same expected least-zone coverage and expected total. The asymmetry is an arbitrary tie-break, not measured geographic priority. A presentation or operating policy must disclose the tie or explicitly protect worst-zone outcomes.

The 20 rows are independently reproduced by two enumerations of 45 placement choices. The verifier uses scaled integer minimum coverage and fills east monotonically conditional on each possible west shipment, rather than considering every central shipment pair. Run `python -I run.py | cmp RESULTS.csv` and `python -I verify.py`. These results assume perfect dispatch-time information, no travel delays/cost, intact local depots and only two demand regimes. No human study, field delivery, data-fit, forecast, funding observation, FY2025 access, protected benchmark or reviewed package change.
