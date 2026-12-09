# RQ5 design rehearsal: balancing order does not remove advice carryover

**Implemented and verified on fictional decisions only.** This adds an experimental-design check, not a human-subject result, model improvement, or application deployment. The protocol was fixed before scoring. The fixed allocation algorithm and both scripted final-plan states use the same exact, versioned coverage scorer.

## Design and result

Four case blocks, four fictional decision-makers per block, two cases each, 32 scored potential-outcome rows. Assign two of four people per block to advice-first, giving 1,296 equiprobable assignments. Case order is balanced in pairs of blocks. In the **parallel** design the person remains in the same regime for both decisions. In the **crossover** they switch in decision two; carryover can then affect post-advice unaided decisions. Both ordinary unaided and assisted outcomes are final plans after a second look, not one group's first drafts. There is no stock carryover in this fixture, so the contrast isolates the deliberately imposed behavior carryover.

| Constructed carryover to unaided period 2 | Mean change in exposed unaided score (pp) | Parallel advice-minus-unaided (pp) | Crossover advice-minus-unaided (pp) |
|---|---:|---:|---:|
| None | 0.00 | 10.16 | 10.16 |
| Only types who adopt advice | +15.76 | 10.16 | 2.28 |
| Only an unchanged type | 0.00 | 10.16 | 10.16 |
| All follow their own advice-access final | +10.16 | 10.16 | 5.08 |
| Adverse extreme: previously exposed unaided types send nothing | −11.20 | 10.16 | 15.76 |

The columns average all 1,296 assignments, not reference-population estimates or repeated real participants. Zero carryover supplies a null control. For example, in the adopter carryover construction, the full parallel assignment range is −11.20 to 31.51 percentage points, crossover −6.64 to 11.20. These are ranges under this finite design, **not confidence intervals**. The independent AI-only comparator averages 42.71% least-zone coverage on these same fictional case positions; it is deterministic and not allocated as a human treatment.

If `tau1, tau2` are the finite-roster direct effects in the two periods and `kappa` is mean period-two change in the no-advice outcome caused by earlier advice, then the parallel design expectation is `(tau1 + tau2)/2` in this fixture. Balanced crossover instead has expectation `(tau1 + tau2 - kappa)/2` because its period-two no-advice observations all follow advice. First-period-only expectation is `tau1`; here counterbalancing and duplicated types make `tau1=tau2` by construction. In a real study, first-period evidence does not establish the effect on later tasks. Parallel exposure also permits learning in the advice arm; an actual analysis should state whether it targets ongoing advice access including learning, or an unexposed first-task effect. No assumptions about real carryover magnitude, washout, spillover between participants, recruitment, or power follow from the fixture.

**Manuscript/study design guidance:** Keep a separately randomized, unexposed human-only arm with the same case coverage and second-look time. Draw the AI-only comparator from a versioned policy that never sees drafts or hidden outcomes; report it descriptively. If participants cross over, label post-advice no-advice decisions as previously exposed rather than as a clean human-only comparator. Predefine the first-block estimand, case order, handling of missing final decisions, and retention policy, and obtain institutional approval before collection. No existing study was changed.

## Reproduction

- `PROTOCOL.md` and `score_dispatch.py` are checksum-pinned in `INPUTS.sha256`. The scorer matches Git blob `473dd01760a5d1dc8f5ea433461aa82081f9a2ea` ([prior shared scoring contract](https://github.com/leonmarienga/ML-thesis/blob/d71c51806b5d58a1e9059b8ec2f39f9eece64174/research/followup_20261128/rq5_arm_replay/score_dispatch.py)).
- `run.py` constructs the exact score ledger and enumerates all assignments with Python fractions. `verify.mjs` independently implements all frozen-card quantity constraints, exact integer-tick scoring, action selection and bit-mask assignment checks. Two clean repeated outputs matched byte for byte; a changed crossover mean was rejected.
- From this directory: `sha256sum -c INPUTS.sha256`, `python -B run.py | cmp - RESULTS.json`, `node verify.mjs RESULTS.json`. No third-party package, personal data, protected funding outcomes, or alteration to the frozen Track A benchmark or sealed review package.
