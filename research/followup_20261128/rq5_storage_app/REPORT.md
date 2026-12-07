# RQ5: fictional WSGI request-to-storage integration
**Implemented and replay-tested in process; not deployed.** The [earlier WSGI fixture](../rq5_app_boundary/REPORT.md) stored decisions in memory, and the [later SQLite adapter](../rq5_storage_gate/REPORT.md) tested persistence separately. This new slice connects them through a versioned request contract and reuses the pinned phase and score behavior without changing either prior implementation. See the [locked protocol](PROTOCOL.md). It does not bind real users, Django, a browser, or a network listener.

## Implementation and checks

A bounded JSON endpoint accepts only the stated fields for initial, review and final phases. The harness supplies a fixture key in the server-side environment and supplies elapsed time through a separate callable; a request body, query or ordinary header is not a source of identity, assignment or time. A conflicting committed ID returns HTTP 409. An identical repeated write returns only the previous status, with no second mutation. Phase-eligible hybrid review returns fictional advice; unaided review has no advice and terminal review cannot retrieve the earlier recommendation. Response headers always specify private/no-store. The route does not export scores, internal state, decision clocks or exceptions.

- **39 responses per clean run:** 18 inputs refused before sampling the clock, 4 further invalid-ID or unavailable clock/storage checks, and 17 workflow responses. Thirty-eight passed through Python's WSGI validator; one malformed declared length was tested directly at the adapter because the validator rejects that environment before the app.
- **Durable restart and retry:** a fresh app instance over the same database returned the saved status for a reordered, whitespace-varied but equivalent final request at the cutoff. A different plan with that ID returned 409; in both cases the database projection was unchanged. A different ID did not create a second final.
- **Phase and scoring:** before the review boundary neither arm saw advice. Eligible repeated hybrid reviews returned it; repeated unaided reviews did not. At cutoff the unsubmitted hybrid case closed with null primary score, while the submitted infeasible case retained zero. A direct readback from a fresh SQLite connection verified one final receipt, two initial receipts and the separate terminal values.
- **Response scope:** all 39 emitted precisely the expected JSON headers and public response fields, including the three temporary-unavailability cases outside the workflow and the rejected backward clock within it.

The initial harness attempts exposed missing WSGI test metadata and a malformed request environment outside validator coverage; these harness setup problems were corrected without changing the application or expanding the protocol's claims.

## Replay and limits
```sh
bash check.sh | cmp - CHECK.json
```
The runner checks four pinned dependency hashes and the protocol digest, uses Python standard-library code in a clean directory, and never opens a socket. Three runs produced the same receipt on the current Linux/Python 3.12 environment. This is not a browser/proxy cache test, a security or production-identity audit, a verification of deployed clocks, a participant study or an independent causal result. The harness clock is sampled before the transaction; waiting-time semantics and actual server-side enrollment must be defined and verified before any approved live experiment. The next eligible increment is a reviewer-facing fictional interaction with an explicit advice-clearing and browser isolation check. No frozen Track A, FY2025 or sealed supervisor-review artifact changed.
