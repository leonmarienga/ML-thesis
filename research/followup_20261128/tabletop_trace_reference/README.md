# Prospective tabletop: synthetic trace instrumentation checks

This supplements the [prospective service protocol](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/tabletop/PROTOCOL.md) without changing that release. It is a test of a reference state machine, not the legacy Django proposal, a deployed study, a collection interface, the full transport evaluator or a comparison of treatment effects. It uses fabricated event IDs and allocates no real resources.

## What the check adds

The original toy dry-run compared choice vectors, so its equivalence rule rejects an explicit rejection when the committed initial choice already equals the advice. That behavior was independently reproduced against the earlier pinned checker. An identical vector cannot identify the participant's action. The reference logs a distinct explicit accept, edit or reject action and validates it against the vectors without inferring agreement from equality. A no-change edit is not an edit; a user interface would need to preserve the explicit action or offer a separate no-change path. No supplied data establishes how real decision-makers would use it.

The assisted sequence requires an immutable initial vector before release of the exact pinned advice vector/version and permits one terminal submission, timeout or withdrawal. The unaided arm cannot reveal or acknowledge advice. An exact retry on the same event ID is idempotent; a conflicting retry cannot alter state, and a different ID cannot add a second terminal event. Timeout and withdrawal are unscored, distinct from infeasible submitted plans. In the toy scope a supported numeric submission that violates stock, route or nonnegativity is recorded unchanged with score zero and a failure reason. Malformed payloads are rejected, not interpreted as welfare outcomes. A closed zone with positive need stays in the denominator.

## Reproduce and boundaries

Run `python test_ledger.py`, then compare stdout with `qa.json`. The standard-library test checks all six event orders for each response type (18 traces), stale and altered advice, retry neutrality, six terminal non-submission paths, and exact-rational scoring on open and closed toy scenarios. Two runs yielded the same report.

A future approved pilot still requires study software, server-authoritative concurrent transactions, a recorded versioned scenario assignment, exact feasibility parity with its study evaluator, no pre-reveal delivery of recommendation data to clients, an actual retention/deletion workflow, accessibility checks and written institutional ethics/data-protection clearance. A withdrawal event here does not implement erasure or consent. There were zero participants, no access to existing participant logs, and no FY2025 outcomes. Do not publish or reuse real participant traces in GitHub.
