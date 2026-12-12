# Three-packet fictional relief exercise: browser integration

**Implemented and replay-tested.** The browser now traverses the persistent three-packet gateway rather than the older single-packet fixture. The browser shows the current public planning card, the stock reported by the gateway, and a draft followed by a second look and a final submission. The host assigns each fictional browser context. Every intercepted fixture request enters the unchanged Python WSGI gateway in a fresh process with the same viewport-specific SQLite store; no HTTP listener is opened.

| Prespecified check | Observed result per replay |
|---|---|
| Complete browser trajectories | Unaided and hybrid in both 1180×850 and 360×740 contexts. All four completed RED → BLUE → GREEN, with stock 8 → 5 → 3 → 1 from explicit human-scripted quantities. These are two fixed arms on two viewport sizes, not four independent episodes. |
| Second look and reload | 36 reloads across draft, review and final boundaries. No advice visible before the second look, on reload before reopening, after a final, or in unaided. Each hybrid recommendation matched a separate JS enumeration and both requests for that review agreed. |
| Refusals and duplicate writes | 12 repeated finals returned the original receipt, 12 changed finals and 4 future finals were refused. Readback matched the expected persisted packet, phase and stock after each sequence. |
| Response boundary | 156 actual WSGI replies checked against exact keys and private/no-store. No private scores, arm IDs or participant records emitted. No uncaught browser errors or unexpected external calls on these runs. |

Two fresh SQLite runs produced identical JSON. The first development run failed because its hand-written expected RED recommendation was reversed. That assertion was replaced by explicit enumeration of feasible allocations and the pinned ordering, not relaxed or changed in the underlying app. The app does not choose or apply a suggestion in place of the reviewer. The same submitted quantities in this test intentionally isolate rendering and persistence; no performance comparison follows.

## Replay

With Python 3, Node, Playwright Core and the pinned Chromium executable installed:

```sh
sha256sum -c SHA256SUMS
CHROMIUM_PATH=/absolute/path/to/chromium sh check.sh | cmp results.json -
```

From the repository layout, the sibling gateway is used by default; use absolute `GATEWAY_PATH` for a separately recovered copy. `PLAYWRIGHT_MODULE` can point to an existing Playwright Core package. The runner verifies the browser and the sibling gateway manifest before opening the two fresh fixture databases. See the [locked protocol](PROTOCOL.md). AI-only and missing dispositions remain in the separate [gateway replay](../rq5_sequential_gateway/REPORT.md), not a hidden browser condition.

This is a research fixture for supervisor inspection, not a live application. It proves neither operational benefit nor a causal human–AI comparison, and does not certify accessibility, enrollment, time limits, deployment credentials, service-worker or proxy controls. No participant research, funding outcomes, changes to Track A or updates to the sealed review archive.
