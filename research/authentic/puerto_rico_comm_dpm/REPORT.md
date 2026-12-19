# Puerto Rico: distinguish service disruption, physical proxies and delivery clocks

**Status:** source evidence verified for two historical episodes; not admitted for funding fitting or scored as operational evidence. The paired English/Spanish primary editions of the FCC's two reports agree on their totals. Exact historical availability to the intended decision-maker remains a separate gate.

## Fiona, Puerto Rico (DR-4671)

The [declaration notice](https://www.govinfo.gov/content/pkg/FR-2022-10-25/html/2022-23129.htm) establishes September 21, 2022, not the hour. The FCC uses a nominal noon EDT (16:00 UTC) snapshot on each report date (cover pages). Puerto Rico uses UTC−04:00 year-round. The page-2 plot in the Sept. 23 English edition bears a separate 10:51:11 AM reporting-time label; neither is a receipt time for the page-5 table. The DIRS regime had stopped covering USVI on Sept. 19 for Fiona; the two aggregates concern Puerto Rico, not Puerto Rico plus USVI.

| Nominal date | Reported sites | Out | Power | Transport | Damage | Up on backup | Printed % out | Recomputed % out |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2022-09-21 | 2,498 | 748 | 676 | 72 | 0 | 629 | 29.90 | 29.944 |
| 2022-09-23 | 2,522 | 614 | 532 | 77 | 5 | 371 | 24.40 | 24.346 |

Sources, cover and aggregate page: [Sept. 21 English](https://docs.fcc.gov/public/attachments/DOC-387449A1.pdf#page=5), [Sept. 21 Spanish](https://docs.fcc.gov/public/attachments/DOC-387449A2.pdf#page=5), [Sept. 23 English](https://docs.fcc.gov/public/attachments/DOC-387541A1.pdf#page=5), [Sept. 23 Spanish](https://docs.fcc.gov/public/attachments/DOC-387541A2.pdf#page=5). Preserve both the Sept. 23 printed 24.40% and the simple ratio (24.3% to one decimal); the reason for the discrepancy was not established. Cause columns sum to the reported outages in both snapshots. Power accounts for 90.37% and 86.64% of those reported outages. These are source-classified causes, not asset surveys. Backup-powered sites are up, and a higher or lower total cannot identify which sites closed, were restored or entered the reporting frame. No customer access, humanitarian demand, or FEMA funding can be inferred from these counts.

Bounding the unknown declaration hour with its full Puerto Rico calendar day gives −12 to +12 hours for the Sept. 21 nominal observation, and +36 to +60 hours for Sept. 23. Only the second is unambiguously after declaration and before +72 at the *observation* stage. Neither edition has an authenticated first-public or decision-maker receipt time here.

## Maria, eastern Puerto Rico (DR-4339)

The [declaration notice](https://www.govinfo.gov/content/pkg/FR-2017-09-28/html/2017-20737.htm) establishes Sept. 20, 2017. [JPL](https://www.jpl.nasa.gov/news/nasa-damage-map-aids-puerto-rico-hurricane-response/) documents Sept. 21 radar acquisition and Sept. 22 delivery of its *eastern* damage proxy map to responding agencies including FEMA. The [NASA Photojournal page PIA21964](https://science.nasa.gov/photojournal/nasa-damage-map-aids-femas-hurricane-maria-rescue-operation-in-puerto-rico/) lists an image addition date of Sept. 26. Treat this as a dated public edition, not proof that no earlier public release existed. FEMA's distinct derived damage-density map and field dissemination have no authenticated receipt timestamp in these sources. The NASA map is a proxy for ground and surface change; its reported performance can be less reliable in vegetated or flooded areas. It is not a structure count or humanitarian need measurement. It does not certify any western product.

Expressing all day labels as Puerto Rico local dates for sensitivity, acquisition spans 0–48 hours from the declaration, agency delivery 24–72, and the public catalogue date 120–168 (bounds, not point estimates). The exact cutoff, timezone of day-only delivery reporting, recipient-side log and identical file bytes were not independently authenticated. A qualifying nominal day is therefore an **agency delivery lead**, not an admitted decision-time feature. Do not replace the delivery day with the acquisition or catalogue day.

## Admission criteria

Keep aside all source rows above until the intended decision setting has distinct observed-at and available-by clocks, exact edition and geography, and a documented comparability rule for participating providers or coverage. An earlier dated FCC edition alone does not certify pre-declaration access. Start a broader comparison by specifying eligible hurricane episodes and equivalent windows before reading funding values; availability-dependent omissions are not zero damage. A radar-derived physical proxy, a reporting-provider service proxy and signed obligations are three different variables. No new historical target, participant data, model result, or FY2025 outcome was accessed. Track A is unchanged.

Run `node verify.mjs` to recalculate the source aggregates and bounds; this verifies arithmetic, not network delivery.
