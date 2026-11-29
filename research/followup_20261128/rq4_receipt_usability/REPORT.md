# RQ4 endpoint guard: physical receipt, usable receipt and verified receipt

**Scope:** historical motivation plus a synthetic endpoint acceptance test. This is not field validation of the [fixed-shipment arrival sensitivity](../rq4_arrival_yield/REPORT.md) or an estimate of a 10% or 25% shock. The [optional manuscript Appendix G](../manuscript_arrival_annex/APPENDIX_G.md) and the fixed supervisor copy are unchanged.

## Documentary evidence

The World Food Programme's [2025 global losses report](https://executiveboard.wfp.org/document_download/WFP-0000173491#page=16), revised paper WFP/EB.A/2026/8-D/Rev.1, Annex I paragraphs 16–19, describes flood-blocked road transport between Bangui and Birao in the Central African Republic. The shipments were loaded in May 2024 and the report attributes 18.314 metric tonnes of vegetable-oil losses to this corridor. The oil physically arrived in January 2025 after its recorded 31 October 2024 best-before cutoff and could not be distributed under that operation. This is a documented programme disposition, not a general food-safety rule. Exact arrival days, the total corridor dispatch denominator, route-level receipt versions and comparison loads are not given. The report's post-delivery accounting begins at arrival in the recipient country and ends before distribution to people (paragraphs 2–4); its country totals and threshold-selected narratives do not supply empirical route yields or unmet need.

[CRS Emergency Field Operations Manual, Receiving Goods](https://efom.crs.org/supply-chain/logistics-dispatching-and-receiving-goods/#potential-receiving-problems) separates an initial receipt with the count still pending from later counting and inspection. This is an operational example of two clocks, not a claim that CRS was involved in the WFP case. Preserve consignment and lot identity, the agreed location, compatible units, the effective event time, and the time a verified result became available. Store distribution and subsequent welfare outcomes separately. An alternate warehouse requires an explicit definition of acceptable destination, not silent equivalence.

## Synthetic check

Both policies dispatch 100 fungible units. Under a four-day horizon and a single named receiving hub:

| Policy | Physical at target by day 4 | Usable there by day 4, in hindsight | Verified usable as of day 4 | Verified usable as of day 6 for the same horizon |
| --- | ---: | ---: | ---: | ---: |
| A | 90 | 30 | 20 | 30 |
| B | 80 | 80 | 50 | 80 |

Both physical and programme-eligibility cutoffs are inclusive in this fixture. Sixty of A's units reached the hub on day 4 after their day 3 use-by limit. B's other 20 units arrive elsewhere, so they do not enter the target count. Late documentation revises the verified view without changing the day-4 physical horizon. A leads on physical arrivals, B on usable arrivals. The hypothetical arrivals and eligibility are known to the synthetic evaluator; a real decision-time dataset must not back-fill them from later evidence. Lack of verification is not zero physical arrival, loss, or a proven unusable lot. Partial receipt and contradictory pending records are outside this toy check, which uses whole lots and a single eventual count at the agreed destination. The confirmed count is not the complete operational truth, and neither an observed arrival nor a distribution is a proxy for latent need.

Run `python -I -S check.py | cmp - checks.json`. The fixture checks rank reversal, horizon versus evidence vintage, exact destination, and rejection of duplicate lot identities. No real manifests, fiscal outcomes, participant data or models were accessed.
