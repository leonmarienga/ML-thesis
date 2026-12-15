# RQ4/RQ5: equally many delivered units need not complete the same service

This is a fictional extension of minimum-zone allocation metrics. Each household needs both A and B. Loose A and B receipts are known only as marginal counts within a zone, while a verified kit delivers both items to the same household. The mechanism, budgets, selection, and tie-breaks were fixed in the [protocol](PROTOCOL.md) before execution. The earlier [hidden commodity-mix study](../bundle_mix_bounds/REPORT.md) changed the composition of local demand; here every demand is fixed and the unresolved quantity is the overlap of recipients.

For a zone with n households and k verified kit recipients, let a and b be the loose receipt counts among the remaining n−k households. The exact logical bounds on complete pairs are k+max(0,a+b−(n−k)) and k+min(a,b). Disjoint and nested receipt sets attain the limits wherever feasible. For a minimum across zones, take the minimum of the respective lower bounds and the minimum of the upper bounds; the construction permits recipient sets to be formed independently across the two zones. These bounds are not probabilities.

| Handling budget | Extra cost per kit | Best unit-based plan: units / guaranteed minimum pairs | Guaranteed-floor plan: units / guaranteed minimum pairs | Undominated (units, guaranteed minimum pairs) |
| ---: | ---: | ---: | ---: | --- |
| 8 | 0 | 8 / 0 | 8 / 2 | (8,2) |
| 8 | 1 | 8 / 0 | 7 / 1 | (7,1), (8,0) |
| 8 | 2 | 8 / 0 | 4 / 1 | (4,1), (8,0) |
| 10 | 1 | 8 / 0 | 8 / 1 | (8,1) |
| 12 | 1 | 8 / 0 | 8 / 2 | (8,2) |

Each zone has four households, so one guaranteed pair is a 25% minimum complete-service fraction. At budget 8 and overhead 1, the seven-unit solution uses one kit in one zone. In the other, two loose A and three loose B receipts force one overlap among four households. The balanced loose plan at the same budget sends each zone two of each; it can reach two complete pairs per zone but guarantees zero. At overhead zero, a two-kit-per-zone plan and the loose plan have the same 8 delivered units, the same 4 units per zone and even the same per-commodity totals. Their guaranteed complete-service floors differ (2 versus 0). The unit objective can tie a stronger plan; the reported unit comparator follows the prespecified tie-break and is not a claim about all unit-maximizing plans.

Use complete-pair counts only where goods are genuinely complementary and receipt co-delivery is verified. In a prototype, show unit delivery, the logical complete-service interval, verified joined receipt scope, and the handling tradeoff separately. A kit on a dispatch manifest is not proof of household receipt. The fixture assumes delivered counted kits, distinct kit recipients, no duplicate item receipts, and no redistribution or loss after receipt. It does not estimate real logistics performance, recommend a field policy, rank human versus AI effectiveness, or justify collecting recipient identities; an approved and auditable aggregate co-delivery count could suffice for this metric if the assumptions are met.

[Results](results.json) cover 574 stock-feasible decisions, 21 budget/overhead cells, and 9,609 feasible decision/cell combinations. A separate Node enumerator used explicit fictional recipient sets to recompute all optima and frontiers without the analytic bound. From clean copies, `sha256sum -c PROTOCOL.lock`, `python -IB run.py | cmp - results.json`, and `node audit.cjs | cmp - CHECK.txt` passed. No observed households, protected funding values, or physical shipments were used.
