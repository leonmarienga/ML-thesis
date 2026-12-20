# Emergency-power cost phases and the $10 million initial-obligation boundary

**Verified source and conditional arithmetic only.** [FTA Report 0146, Section 3 and Table 3-3, PDF pp. 25–26](https://www.transit.dot.gov/sites/fta.dot.gov/files/docs/research-innovation/147716/bus-exportable-power-supply-system-use-strategy-investigating-use-transit-buses-emergency-generators.pdf#page=26) presents representative operating configurations derived from FEMA Regions I–III costing. The inputs are bundles, not unit prices per generator, national tariffs, or line items from any mission in the 95. The [National Transportation Library catalogue](https://rosap.ntl.bts.gov/view/dot/44111) dates the report to November 2019, not earlier mission receipt. Do not backdate it or count components twice.

For illustrative duration `d≥4`, the three clocks are daily-only `d×rate`, four additional early days `d×rate+early`, or four differently priced days inside the same total `(d−4)×rate+early`. The official table describes a four-day early phase; these are mutually exclusive scenarios, not three empirical accounting rules. At exactly $10M the amount is on or above the DFA4/DFA5 boundary used here.

| Illustrative configuration | First day at or above $10M: daily / additive / replacement | Days whose boundary side changes with convention |
| --- | --- | --- |
| Type II | 32 / 27 / 31 | 27–31 |
| Type III | 34 / 31 / 35 | 31–34 |
| Type IV | 100 / 95 / 99 | 95–99 |
| Type II + III, full concurrency with separate charges | 17 / 13 / 17 | 13–16 |

At 31 days, Type III costs $9,265,900 / $10,290,200 / $9,094,600 under these assumptions. At 13 days the hypothetical concurrent II+III result is $8,006,700 / $10,555,000 / $8,091,400. The second configuration needs two distinct charged teams over the same days; shared overhead, sequential handoff, date changes and action coverage could invalidate it. No exact original scope or actual rates were joined. If the supported scenarios straddle the boundary, leave the band unresolved rather than choosing the convention that matches the historical label.

## What to add to the existing source packet

For a selected initial assignment, match the dated resource request or explicit directing document and signed original action before pricing. Capture separately: staging dates, original versus reissue, team type and actual or planned team-days at the applicable cutoff, phases and concurrency, provider/region, included overhead, and which phase and time interval the initial action covers. Keep actual execution out of the predictors unless it was known then. [FEMA IS-815](https://emilms.fema.gov/IS0815/groups/261.html) documents assessment fields such as required kilowatts and a material list. Seek de-identified counts by required kW and connection materials only for the dated assessment linked to the request; a facility's existing assessment may be old and is not proof it was requested or served during the event. No facility data needs to be accessed for this check.

Run `node replay.mjs | cmp - RESULTS.json`. Every first crossing was checked by enumerating integer days 4–150 and separately solving the exact inequality. The simulated duration/phase rows do not add a new record to the 95-mission roster. No outreach, model fit, FY2025 access, or change to the superseding 108-page review package.
