# Offline three-arm rehearsal with a computed, independent AI-only path

**Disposition:** Implemented and tested for a tiny fictional case bank. No participant outcome, trial, deployed application or operational claim.

The earlier [three-arm harness](../rq5_arm_replay/REPORT.md) used a scripted stand-in for AI-only. This companion combines the existing [target-blind planner](../rq5_blind_policy/REPORT.md) and the unchanged [common evaluator](../rq5_common_score/REPORT.md) in one local rehearsal. All arms receive the same three public planning cards in the same order, start with eight units, and keep their own stock. AI-only computes its plan before it receives any evaluation data; the hybrid suggestion uses the same selector on the hybrid arm’s own stock. Neither a hybrid draft nor a hybrid recommendation is substituted for the AI-only trajectory.

Each arm's request is checked on the current card at the upper arrival bound. This guards against infeasibility, including oversupply within the modeled range. Accepted requests dispatch and decrement stock by units sent. Requests that would be infeasible dispatch nothing and record a zero primary score; an absent final dispatches nothing but has no score. Every ledger is frozen first, then scored on the same 27 within-band realization paths. Scoring arrivals cannot change a selection or stock entry, and an out-of-band realization is not supported in this fixture.

| Scripted variant | Final stock: human / AI / hybrid | Hybrid primary scores on all-point path (RED / BLUE / GREEN) |
|---|---|---|
| Accept each suggestion | 0 / 0 / 0 | 27/64, 0, 0 |
| Two overrides, then missing | 0 / 0 / 4 | 7/32, 0, unscored |
| Infeasible first request | 0 / 0 / 2 | 0 (infeasible), 0, 3/8 |

The two independent comparators did not change under any hybrid variant. Accepting every suggestion in this fixture reproduces the AI-only actions and scores, as it should with identical public inputs, stock and policy. The independently scored all-point path gives the computed AI a larger RED minimum than the scripted unaided comparator (27/64 versus 9/32), but the latter has stock left for GREEN (3/8 versus zero). Equal summation across these three packets reverses that RED-only order (42/64 versus 27/64). This is a test of trajectory accounting and myopic choices, not an empirical claim, a recommendation to defer supplies, or support for a particular weighting.

## Verification and scope

Three exact source SHA-256 pins are checked before importing the optimizer. The independent verifier uses one-commodity bounds and rational arithmetic, and checks 27 frozen plan decisions and 729 replay score cells across three repeatable script variants. Rows share cards, evaluations and scripts; they are not independent cases, training records or a trial sample. Both command transcripts match on repeat. The clean replay refuses modified source bytes. Transport, staffing and behavior assumptions remain synthetic.

```sh
sha256sum -c SHA256SUMS
python3 -B -S rehearsal.py | cmp RESULTS.json -
python3 -I verify.py | cmp VERIFICATION.txt -
```

This replaces no released component. Remaining gates include integrating the comparator into the persistent study interface, validating authenticated review timing and disclosure on approved fictional sessions, choosing registered comparator and missingness rules, and securing institutional and supervisor clearance before any participant work. No historical funding records, Track A or FY2025 outcomes were accessed.
