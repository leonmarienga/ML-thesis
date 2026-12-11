# Three-packet request-to-stock integration for the fictional study

**Implemented and replay-tested offline.** The earlier [request gateway](../rq5_storage_app/REPORT.md) handled a single packet, and the [multi-packet restart experiment](../rq5_restart_experiment/REPORT.md) accepted a frozen disposition. This increment connects the pinned target-blind policy and feasibility evaluator to persistent stock: the adapter computes the disposition before committing the packet, using only that session's stock and public planning card. See the [locked protocol](PROTOCOL.md).

| Check | Result |
|---|---|
| Durable three-arm trajectories | 27 computed dispositions and balances across nine fictional sessions matched all archived plan rows. AI-only and unaided paths stayed identical under all three hybrid script variants. No archive plan or score supplied live state. |
| Manual second look after a fresh gateway instance | 18/18 reviews recovered their draft phase. The nine hybrid cases received the matching recommendation; nine unaided cases received a status with no advice. After closure, all 18 old review calls were refused. |
| Final retries and state consistency | All 17 submitted manual finals returned their original status on an equivalent request to a fresh instance, with no state change. All 17 changed finals and 12 future-packet calls were refused without mutation. Nine AI-only and one missing final were private harness actions; their own repeats did not mutate stock. |
| Public response boundary | 144 responses checked through WSGI: 88 accepted, 4 malformed, 3 unassigned/unsupported and 49 conflicts. No private score, arm, draft or internal identifier was emitted. All responses marked private/no-store. |

The chosen boundary distinguishes a logical phase from elapsed time. For manual arms, the gateway records a fictional draft before review. Both arms then get a second-look step, but only hybrid receives advice. AI-only has no public request path in this fixture. Final closes a packet, saving the receipt and updated stock/cursor in one SQLite transaction. The request adapter does not accept a status, arm, stock override or timeout command from the public request body. Missing is an explicit harness action; it is not evidence about a participant choosing to quit or a verified clock cutoff.

The RQ5 policy has not been re-trained and no realized arrivals or scores were evaluated. A separate JS verifier enumerated the fixed card choices and independently checked 18 AI/hybrid decisions or suggestions and all 27 stock transitions and dispositions. Two runs in clean directories matched exactly; modifying a pinned input refused the run before computing any response. The fixed card/script set is not 27 independent cases and the result estimates no human or operational effect.

## Replay

```sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py | cmp RESULTS.json -
node verify.mjs | cmp VERIFICATION.txt -
```

This is a no-listener, in-process fictional fixture. It does not implement real enrollment, secure credentials, study clocks, browser or proxy behavior, production privacy, crash/concurrent-worker guarantees for this adapter, or university/ethics clearance. Prior process-exit and browser harness results remain separate. No cleared participants, live relief, protected data, changes to frozen Track A, FY2025 outcomes, or revision of the sealed 84-page package.
