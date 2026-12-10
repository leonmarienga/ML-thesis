# Complete-kit routing with uncertainty about local stock and road access

**Exact fictional logistics test.** Two components must meet at the same destination to form a useful kit. We crossed 141 feasible dispatch plans with 55 probability laws which hold both the route-state distribution and the local stock distribution fixed, changing only their dependence. The design extends the two-route service-threshold model to non-substitutable kit components and a dependent local stock state. It does not estimate actual supplies, travel reliability, aid effectiveness or human behavior.

## Results

All plans deliver an expected 7.5 shipped components under all 55 laws. At the independent stock law, plans with identical expected receipts nevertheless range from 37.5% to 87.5% for serving every zone with at least one complete kit. Their expected least-served-zone result ranges from 0.75 to 1.25 kits out of two. Changing dependence alters expected total useful kits for 104 of the 141 plans.

The equal split of A and B across routes is the unique independent-law optimum and unique robust policy under the declared two-stage objective. It achieves 1.25 minimum-zone kits, 3.75 total complete kits (out of six), 87.5% probability all zones receive at least one, and 37.5% probability all zones receive two, under every examined law. It has zero regret in the primary objective relative to the best plan selected separately for each law. Five different plans can be selected by the law-specific tie-break on the combined objective. There is no gain from optimizing over law uncertainty for this balanced fixture.

## Why the guarantee holds here

With neither route, the local stock has only one component type and yields no kit. With both routes, every zone has two complete kits regardless of local stock. With exactly one route, six delivered components plus three existing components cannot physically form six kits, which would require twelve components. The least-served zone therefore cannot exceed one kit. The equal split attains these three statewise limits and hence maximizes any mixture of the states for the primary objective, including outside the sixteenth-grid laws. The secondary uniqueness finding was verified only on the tested laws. It does not establish equal splitting as a general logistics rule.

The result depends on the symmetry of fixed shipment and demand, successful routes reaching all three zones, no response after dispatch and no substitutions. The condition that all zones have the same stock type is a deliberate stress fixture. In realistic follow-up, test asymmetric stocks and recipient eligibility before interpreting any optimum.

## Reproduce

```sh
sha256sum -c PROTOCOL.sha256
python -I -B run.py /path/to/new-run
gzip -n -9 -c /path/to/new-run/scores.csv | cmp - SCORES.csv.gz
cmp /path/to/new-run/summary.json SUMMARY.json
node verify.cjs SCORES.csv.gz SUMMARY.json
```

Two runs matched all outputs exactly. A separate JavaScript evaluator checked all 7,755 plan-law cells, both optimization ties, and the statewise primary bound. The protocol was hashed before execution; the initial hard-coded volume check was corrected to six times the two fixed route-success probabilities, with no change to the design. This is a synthetic engineering and evaluation check, not evidence of operational improvement.
