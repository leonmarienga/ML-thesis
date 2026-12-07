# RQ5: fictional cross-process decision storage and receipt recovery

**Implemented and tested across independent Python processes, not deployed.** The [prior WSGI fixture](../rq5_app_boundary/REPORT.md) serialized writes in one process. This change tests the next storage boundary with SQLite and two fixed fictional sessions. It does not modify or connect the WSGI/Django application or create a participant dataset. The [locked protocol](PROTOCOL.md) was hashed before testing.

## Implementation

The adapter reconstructs the exact state for one fixture inside a SQLite write transaction and uses the pinned existing [phase/advice gateway](../rq5_advice_boundary/REPORT.md) and [dispatch scorer](../rq5_common_score/REPORT.md). Initial or final write requests use a fixture-scoped request ID and a canonical action/payload hash. A successful write and its minimal status receipt commit in the same transaction. Strictly identical retries return the same status without advancing time or writing another decision; a reused ID with a different action or payload conflicts. Read-only review responses are not saved as receipts and are reevaluated against the phase gate. The review action can advance the fixture's trusted time and, when due, close it unscored. This design gives the caller no route to fetch the other arm's advice from a write receipt. It assumes local trusted fixture context; it does not authenticate real identities or warrant response isolation through a deployed stack.

## Evidence

Three clean runs used Python 3.12.16 and SQLite 3.53.1 on the same Linux host. Each run exercised these separate databases and read them back through a fresh connection independent of the storage adapter:

| Fixture test | Result per clean run |
| --- | --- |
| Eight independent processes, eight distinct final IDs | One recorded final, seven already closed responses; one durable final receipt |
| Eight processes, one identical request | Eight matching status responses, one actual final and one receipt |
| Eight processes, one ID with two different payloads | Four matching status responses for the winning payload and four conflicts; one durable final receipt |
| Abrupt process exit before commit | Neither final nor associated receipt survived |
| Abrupt process exit after commit, before returning to caller | Both final and receipt survived, and the exact retry returned the saved status |
| Eight ordered comparisons to the pinned in-memory gateway | Arm/time advice gating, rejected backward time, submitted infeasible score zero, and timed-out score null matched |

The other fixture's state did not change during each race; identical initial-write IDs remained independent across fixtures. The stored final matched the pinned scorer through the original gateway and SQLite integrity checks passed. Eight additional invalid-context or envelope cases were refused without changing the state. A mutation disabling receipt replay broke the expected retry assertion. The tests do not measure throughput, general deployment concurrency, host or power failure, or test production authentication, CSRF, browser/proxy cache, trusted assignment, consent, alternate browsers or an independent human effect.

## Replay

From this directory, run `bash check.sh | cmp - CHECK.json`. The runner checks dependency and protocol digests, creates a clean work directory and uses only the Python standard library. Linux fork and local SQLite are required for this exact process harness. No participant information, real web identities, actual admission, production listener or FY2025 outcomes were used. The six-chapter supervisor-review edition and frozen Track A remain unchanged. Next: bind the adapter to trusted server context in a fictional request layer and check actual rendered advice/cache behavior, still without recruiting participants or deploying a live study.
