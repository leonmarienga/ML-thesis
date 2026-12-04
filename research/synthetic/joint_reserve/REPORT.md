# Identical marginal surge forecasts can imply different reserve locations

**RQ4. Constructed counterexample, not an estimate for a disaster.** In this two-zone fixture, each zone has exactly a 50% marginal probability of four additional units of demand, regardless of the assumed dependence. Changing only whether the surges coincide changes where a fixed stock should be placed. This matters separately from forecast accuracy for either zone.

## Design and findings

For joint surge probability j, the probabilities of neither, A only, B only and both are (j, ½−j, ½−j, j). A stock of four units is positioned before demand is visible. At dispatch, demand is revealed; local stock cannot move to the other zone, and a dispatched depot loses one unit of within-horizon throughput. The losses below are aggregate unserved units. Conditional dispatch has no cost beyond this fixed loss and is evaluated separately from the placement decision.

| Placement | State losses (neither/A/B/both) | Expected loss | Probability of ≥5 unmet |
|---|---|---:|---:|
| All four in depot | 0 / 1 / 1 / 5 | 1 + 3j | j |
| Two local, two local, no depot | 0 / 2 / 2 / 4 | 2 | 0 |
| One local A, zero local B, three in depot | 0 / 1 / 2 / 5 | 1.5 + 2j | j |

- **Independence** (j=¼) selects all depot, with 1.75 expected unmet and a 25% chance of at least five unmet. All-local gives 2 expected unmet and no such tail. At perfectly coincident surges (j=½), the independence-selected all-depot rule leaves 2.5 expected unmet against 2 all-local. With nonoverlapping surges (j=0), it leaves 1 against 2 all-local.
- **Optimal expected loss:** for any all-local split, the two single-surge losses sum to 4 and the both-surge loss is 4. For any placement with depot stock, total available after dispatch during both surges is 3; the all-depot plan has the smallest sum of single-surge losses (2). Thus the exact optimal loss over the continuous assumed range is min(1 + 3j, 2). The switch at j=⅓ is between tested grid points; all-depot and all-local tie there. The smallest all-local grid optimum is j=7/20.
- **Objective matters:** over the full 0 to ½ ambiguity range, all-local splits minimize maximum expected unmet (2). All depot and the two one-local/three-depot variants tie for minimum maximum regret (0.5 unmet versus the oracle that knows j, not the future surge). Expected loss is affine in j, and regret is its difference from the pointwise minimum of affine losses and therefore convex. Endpoint maxima justify the continuous-range interpretation of the robust criteria for this fixture. Neither choice is promoted.
- **A total-service metric is not a fairness check.** Every all-local split ties under that metric. In a both-surge state the 2/2 placement leaves two units unmet per zone, while 4/0 leaves 0/4 unmet; the report does not represent those as equally protective. No geographic weights or fairness objective were specified.

A synthetic generator that matches each marginal forecast can still move the policy to the wrong side of this switch. A real application would need defensible within-episode joint demand and depot service evidence, an agreed objective and disjoint evaluation. The 21 laws are sensitivity settings, not independent episodes or estimated event frequencies. The threshold, loss size, exact dispatch information and one-unit throughput penalty are fixture assumptions. No implications for historical obligations or actual beneficiaries follow.

## Reproduction

From this folder, run `python experiment.py /tmp/joint-reserve` and `python verify.py /tmp/joint-reserve` (Python 3.12; standard library only). The solver uses an exact recourse expression and rational weights. The verifier independently enumerates all local/depot dispatch combinations per state and expands each law into exactly 40 equiprobable tokens; it compares 60 recourse states, 315 law-policy rows and 57 selected rows. Two clean outputs match byte-for-byte; corrupted placement rejected. See `verification.txt`, `policies.csv` and `selection.csv`. `PROTOCOL.md` was saved before executing. No protected datasets were opened.
