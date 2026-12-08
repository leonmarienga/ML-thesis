# Keep decision-time briefs, retrospective evidence and simulations separate

This standalone offline prototype component screens evidence before an export. It walks the selected records and every dependency, not just the top-level claims. It emits a typed export disposition and IDs, not the underlying evidence or an operational recommendation. It does not change existing sealed demos.

| Lane | Admitted types under declared scope |
|---|---|
| Historical event brief | Physical or access records with supported domains, exact version receipts by the cutoff and admissible dependencies |
| Fictional policy comparison | Synthetic evidence only |
| Retrospective archive | Historical physical, access, funding and need evidence, kept as separate kinds; none becomes a decision-time input |

For derived brief records, the immediate sources must have been received by the derivative's release, not merely before the review cutoff. A forecast may describe a future valid time; an observation may not refer to a future realization at release. A zero outside the supported domain does not turn unknown into known dry. A later corrected version cannot inherit an earlier version's receipt. Reserved records are not admitted by any lane. The design addresses the version-and-clock separation shown by the Montpelier audit and the support mask documented by the Harvey footprint audit.

Test with `python -m unittest -v test_gate`. The test suite covers 54 lane-kind-population cells, 17 timeline cases, three transitive/selection controls and three CLI cases (including malformed JSON). All scenarios are invented, including the fixtures labelled historical to exercise the gate. An export manifest is a guard on supplied metadata, not source authentication, a trained model, an action authorization or evidence of successful participant evaluation.

The gate must be called only on a governed evidence registry: it does not itself authenticate digests, prove actual delivery, validate semantics of an asserted evidence type, or independently guarantee the identity of an embargoed case if it is falsely tagged. Downstream renderers must pair the manifest with the same immutable registry and preserve the type labels; UI wiring and independent registry verification remain outstanding.
