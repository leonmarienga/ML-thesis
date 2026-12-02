# RQ5 actual-browser acceptance of the fictional replay

**Result:** The shipped RQ5 offline entry point was tested directly in Chromium from a local file, without editing it. Actual native keyboard, labeled controls, layout, audit visibility, and baseline display checks passed at **1180×900, 390×844, and 320×760 CSS pixels**. This is a QA result for the fictional prototype, not a human comparison.

## Exact inputs

- Viewer: [source at a3707968](https://github.com/leonmarienga/ML-thesis/blob/a3707968e2bd720dc1413bcab12b813608a7ddb9/research/followup_20261128/rq5_decision_trace/index.html). Git blob `a094674d0053109fbbbc61ebb27a694764dd5a6e`; SHA-256 `bfd2f713327a21bfea61bcd73fe15b2bd464f1f55aadc317041ff0c926d4fa34`. The branch head supplied for the QA task was `0e841ffaa3eecf5b6fdbab77be45b629cc68fdbd`; the test is tied to viewer bytes, not a moving branch.
- Browser: existing local headless Chromium **158.0.8127.0**, previously unpacked from `@sparticuz/chromium@158.0.0`, executable SHA-256 `1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af`. Node 24.22.3 and Playwright 1.62.1. The system Chromium wrapper had no target; the pre-existing local binary worked, so no new browser download or install was required. A bounded HEAD request confirmed metadata for the alternative official headless-shell archive, but it was not downloaded or tested.
- Launch: headless Playwright defaults (including its internal Chromium sandbox disabled via the default `chromiumSandbox: false`) plus `--disable-gpu`, in the ordinary isolated local executor. No executor sandbox override, privilege change, system install, new browser session for the user or deployment. This is not a browser-hardening test.

## Checks

- Using native Tab, Enter, Space and ArrowDown, exercise all three replay arms, assisted reveal order, exposed and hidden audit, native included-evidence disclosure, arm switching and reset. Validate accessible names through the browser role API, phase status, audit expansion relationship, no input controls, and explicit text denying human-participant evidence, model/operational evidence and participant blinding.
- Validate known outcomes: unaided [3,2,0], weighted service 9/2; automated [3,3,0], weighted service 21/4; assisted [2,4,0], weighted service 5. All displayed feasible and minimum coverage zero. Assisted first displays the same optimizer plan as the automated arm, then the separate scripted override and final dispatch. The audit lists planned, late and untimed records without excluded values.
- Test for document, main and panel horizontal overflow in six states per viewport (including a visible audit and the wrapping evidence hash). Per-viewport context is offline, service workers are blocked and HTTP(S) intercepted; no page errors, HTTP(S) request attempts, interception hits or WebSocket attempts were seen.
- Take one full-page Chromium screenshot at each width with assisted phases complete and both evidence views expanded. Actual sizes: 1180×1981, 390×2775 and 320×3270. The 390-width capture was visually inspected for readability and wrapping; all three had no horizontal overflow and matched their repeat capture byte-for-byte in this environment. Raster equality across different engines/platforms is not implied. PNGs and the browser binary are not part of the Git QA artifact set.

## Re-run

From this directory, supply the exact published HTML and previously verified executable. The script uses Playwright 1.62.1 via local Node modules or `CODEX_PRIMARY_RUNTIME_NODE_MODULES`, verifies SHA-256 pins first, and writes a receipt and three screenshots into a new output directory:

```sh
flock -n ../../.research-continuation.lock node qa_browser.cjs \
  ../../rq5-decision-trace/index.html ../i40/browser-runtime/chromium qa-new
```

The lock option is for the shared local research workspace; outside it, run the same Node command without the workspace lock, with your staged viewer and known executable paths. Compare function fields in `browser-qa.json`; screenshot digests are machine-specific. `repeat-summary.json` describes the second ordinary launch. Use `sha256sum -c SHA256SUMS` for the tracked QA files.

Not verified: other engines or versions, native mobile hardware/touch, screen reader/WCAG conformance, real participant usability or blinding, human/optimizer effects, backend equivalence, field efficacy, or operational deployment. None of the training, evaluation or FY2025 archives were accessed.
