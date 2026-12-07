# RQ5 fictional reviewer flow: local Chromium and durable request replay

**Implemented, visually checked, and replay-tested on two viewports. No deployment or participants.** A small reviewer interface drives the [versioned WSGI fixture](../rq5_storage_app/REPORT.md), [transactional SQLite adapter](../rq5_storage_gate/REPORT.md) and pinned common scoring gateway. The [locked protocol](PROTOCOL.md) calls for a local, isolated browser harness. All traffic for the fixed synthetic origin is fulfilled in process by the harness; there is no HTTP listener. Loading the HTML without that harness disables the decision controls.

## Checked behavior

Two identical clean replays of the final source ran both 1180×850 and 360×740 layouts in Chromium 158.0.8127.0 and Playwright 1.62.0. Each viewport used a fresh database and separate unaided/hybrid browser contexts. Each checks:

- **Keyboard and layout:** native Tab and Enter advance through the two inputs and activate the first decision, then later phases. Both viewports have no horizontal overflow. Screenshots of eligible hybrid review were inspected at both widths: [desktop](proof/hybrid-1180.png) · [narrow](proof/hybrid-360.png).
- **Advice visibility:** no advice before the review phase and none in the unaided arm. The eligible hybrid response appears with a fictional-data notice. An explicitly injected failed request clears the rendered and DOM advice, and a new eligible review can recover it. Once the case times out, the displayed text clears, and reloading does not restore old advice. The tested browser contexts showed empty browser storage, cookies, history state, cache-storage entries and IndexedDB database lists at the checked points.
- **Durable retry and outcome:** reloading and repeating the identical final preserves one receipt and leaves the database projection unchanged. A changed plan with that ID is refused as a conflict. Direct independent SQLite readback distinguishes the infeasible submitted plan's exact zero from the hybrid case's null unsubmitted score. The browser shows public statuses, not private scores.
- **Isolation:** per viewport, 4 page loads plus 13 actual WSGI responses were intercepted, and 1 fixture request deliberately failed. All WSGI replies asserted private/no-store. There were no unexpected requests or uncaught page errors. The harness does not put fixture identity or clock in JavaScript request bodies.

## Reproduce and interpret

```sh
CHROMIUM_PATH=/path/to/chromium bash check.sh | cmp - CHECK.json
```

Exact local Chromium executable SHA-256: `1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af`. The system Chromium launcher had no matching binary, so the already available pinned browser was used; no browser download was required. The runner checks five dependency digests and the protocol before the clean-directory replay. The optional `FIXTURE_SCREENSHOTS` directory captures the current hybrid proof views. Exact screenshot bytes can vary by rendering environment; the outcome receipt records version, counts, viewport and behavioral checks, not a stable raster promise.

This demonstration does not establish browser/proxy cache behavior for a deployed service: the in-process route harness itself intercepts all page traffic. It does not prove production identity, assignment, accessibility conformance, trusted time, network policy, actual AI arm quality or human effect. Ethical and academic approvals are required before any participant evaluation. No new funding labels, FY2025 outcomes, frozen Track A changes, or edit of the already delivered 65-page review package.
