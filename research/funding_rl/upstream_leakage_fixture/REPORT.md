# Target-blind routing: test before feature extraction

**Methodological result, verified on fictional fixtures only.** A label mutation after materialization tests direct held-label reads. It does not test a pipeline that already copied information from a later record into a feature, an eligibility mask or a cached selected-row list. This is a limit of the test design, not evidence that the existing v1 replacement has this flaw.

## Counterexample

The fixtures keep the observed pre-cutoff signal fixed, change an artificial held obligation from 20 to 90, and change a later amendment indicator from 1 to 0. The output pair is eligibility and a toy routing decision. Each column changes an identified input; the same results hold at all four fictional cutoffs.

| Toy logic | Change only held label after extraction | Change held label and late record before fresh extraction |
| --- | --- | --- |
| Direct amount filter | Output changes | Would change from direct label; not needed for identification |
| Later amendment copied into a predictor | Output does not change | Output changes |
| Restrict input to issued pre-cutoff observation | Output does not change by construction | Output does not change |

A deliberately stale cache keyed only by case name hides the later-amendment effect: the fresh extraction detects it, the reused cache does not. A positive-control mutation of the allowed observation changes the strict route, so passing invariance is not merely evidence that a fixture emits a constant. The four clocks are repeated logic checks, not four independent disaster episodes. The four historical rules are not reimplemented here.

## Regression test for the next genuine evaluation

1. Freeze the training roster, learned parameters, random seeds, thresholds, and all legitimate pre-cutoff evidence. Separate evaluation targets from prediction input.
2. Mutate held outcomes and plausible downstream, post-cutoff descendants in an admissible *test copy* before building joins, audit masks, feature tables or caches. Keep case identity and exact cutoff fixed. Test insertions and revisions that may otherwise change row selection.
3. Rebuild twice with separate empty caches and no reused extracts. Compare eligible IDs, feature provenance and clocks, route probabilities, fallback reasons and monetary predictions. Held scoring may change and must stay separate. Add warm-cache tests keyed by authorized input vintage and cutoff, and an appropriate allowed-input positive control.
4. Keep a separate provenance review: a mutation test cannot establish that a timestamp is correct, a source was actually available, or an unmutated descendant is safe. A pass does not repair the original frozen rules or provide independent validation. No use of FY2025 is authorized for this regression.

Run `node research/funding_rl/upstream_leakage_fixture/fixture.mjs` from the repository root. This run used hosted JavaScript and checked all 24 logical outcomes against the expected truth table. No native Node, held-data rerun, funding result or change to the review package is claimed.
