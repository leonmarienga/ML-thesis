# RQ5 restart and atomic-save experiment

## Result

A SQLite experiment restored the exact fictional three-arm decision ledgers and stock balances at **36/36 split points** (nine scripted ledgers, four positions each). A volatile reset lost the cursor on **18/18** in-progress splits; initial and fully finished cases are excluded from that denominator. The parent fixture is the [previously verified three-arm rehearsal](https://github.com/leonmarienga/ML-thesis/blob/3257bed7ff631b90476c5f5a548555187f685bdc/research/followup_20261128/rq5_integrated_rehearsal/REPORT.md). Only fixed plan records were selected; no scores, arrivals or held outcomes enter persistence. This did not rerun scoring.

For each of the 27 packet slots, an actual child process exited at three points: after writing the cursor but before inserting the row; after both writes but before committing; and after committing but before replying. All **81** cases restored the expected row/cursor pair. All **27** post-commit retries were recognized without changing stock. Conflicting retries left the original record unchanged; later-slot requests made before their predecessor were refused. Missing, infeasible and dispatched records are kept separate.

## Interpretation and remaining gates

The independently walked frozen stock transitions match all 27 plan records. Two fresh runs of the restart experiment matched exactly. This is process-exit testing on the tested local filesystem, not a power-loss, cluster, concurrency, identity, production deployment or browser/session test. No user/participant records, authentication paths or live server were involved. The experiment is not a drop-in application component: disposition and advice are inherited from frozen plans, not computed by this persistence layer. Future work must connect transaction and assignment to the trusted study gateway, exercise cross-arm isolation and actual session semantics, and secure approval before human participation. No causal or field-effectiveness result.

## Replay

The original `RESULTS.json` at the linked source revision has Git blob `fb4e3b72b6b96491f33efd35a0364f65d816b97c` and SHA-256 `5d1160fc1fe388b79c2732e57c6ed9bfa86a48821cf46320bff4cf5b73d2e4ff`. Extract `{k: v["plans"] for k, v in original["runs"].items()}` with two-space indent, sorted keys and one final newline to regenerate `PLANS.json`. From the present directory:

```sh
sha256sum -c SHA256SUMS
python3 -I experiment.py | cmp - RESULTS.json
```

No Track A or FY2025 outcomes were opened.
