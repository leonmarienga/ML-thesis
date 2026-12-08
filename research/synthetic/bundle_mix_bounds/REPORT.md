# Synthetic logistics: filled shipment capacity is not useful service

**Executed and independently score-checked.** The [frozen design](PROTOCOL.md) fixes three destinations with four requested units each, six units of each of two non-substitutable commodities in stock, and four available delivery slots at each destination. Regional demand also balances at six of each commodity in every modeled world. Only the local commodity split is hidden. This isolates composition uncertainty without stock shortage, closures, transit loss or a probability law.

The naive fungible accounting says the balanced plan delivers 12 of 12 units of service with every zone fully covered. Exact beneficial delivery credits only the matching commodity. Across all 19 possible local mixes, the unique plan optimizing either worst useful total or worst least-served coverage is the balanced 2+2 in each zone. It guarantees **8 of 12 useful units and at least 2 of 4 per zone**. When the local A-commodity demands are (0, 2, 4), that plan helps with (2, 4, 2) units, despite sending four to every zone.

| Extra exact information about first zone | Admissible worlds | Optimal worst useful total (of 12) | Optimal worst least-zone service (of 4) |
| --- | ---: | ---: | ---: |
| None | 19 | 8 | 2 |
| A demand is 0 or 4 (one extreme observed) | 3 each | 10 | 3 |
| A demand is 1 or 3 | 4 each | 8 | 2 |
| A demand is 2 | 5 | 8 | 2 |

The last two metrics are optimized separately. At an extreme reading their guarantees can be achieved together. At A=1 or 3 some total-optimal ties guarantee only **one** useful unit to the worst-served zone. A geographic safeguard matters even when the aggregate objective appears unchanged. A separate arithmetic control sends exactly four to every zone with matched regional inventory in two ways: one matches the (0, 2, 4) mix fully, while the reversed commodity placement serves only the middle zone. Shipment counts alone cannot distinguish those plans.

## Replay and boundaries

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py | cmp RESULTS.json
python -B -I -S verify.py | cmp CHECK.json
```

The independent verifier generates plans by separate commodity vectors and uses deficit arithmetic instead of the main script's matched-delivery minimum. It reproduces 47,253 plan-world scores over 2,487 plans and 19 worlds, then checks all 149 optimal witnesses across the two objectives and six information sets. Scenario mixes are not equally likely by assumption; these bounds are exact only for the constructed integer set. The study supplies neither actual need labels nor predicted or observed population outcomes. No real deployment, model promotion, FY2025 access or sealed-package change.
