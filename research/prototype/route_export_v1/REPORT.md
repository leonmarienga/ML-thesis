# Self-contained route comparison exports

**Status:** Implemented, browser-tested and independently re-scored as a separate offline viewer. The [sealed version](../../manuscript_hydrology/assessment_support_revision/release/REPORT.md) is unchanged.

The previous [portability audit](../route_export_replay/REPORT.md) found that an archived JSON did not carry the fixture assumptions. Open [viewer.html](viewer.html) locally, choose any scenario with the slider or presets, and use **Download this comparison (JSON)**. The downloaded v1 JSON now records both site demands, shared stock and costs, protected cap, feasible delivery and scoring semantics, and route-state scenarios and weights alongside the displayed policy scores. The probability denominator does not represent site demand. The guarantee considers all four fictional states, including states assigned zero probability at a slider endpoint. The worst expected coverage is a separate quantity based on the allowed joint-probability range.

A clean folder needs only the exported JSON and the standard-library [checker](check.py) to re-score. It does not need the HTML, a sidecar, network access or the archived output table:

```sh
python -I check.py EXAMPLE.json
python -I check.py fictional-route-comparison-v1.json
```

The checker verifies the schema and the named pinned fixture, then recomputes the six metrics for each policy with exact fractions before comparing the serialized numeric values. The embedded provenance is a reference, not a digital signature. Internal consistency is not independent origin authentication, a new optimization, a field validity claim or approval to change the model.

## Verification

- Headless Chromium at desktop (1180 CSS px) and phone (390 CSS px): 40 actual downloads per run, including interior states reached by keyboard, and no page errors, HTTP(S) requests or horizontal overflow. Compared both policies’ six numbers to the visible rounded cards on every download. Each old preset matches the archived legacy JSON bytes after dropping the four appended v1 fields.
- Tested every slider value at all four marginals: 679 possible controls per width, 1,358 encoded payloads independently re-scored. Same bytes at both widths and on the second capture. All 12 deliberately inconsistent controls refused. Actual download tests used five consecutive events per fresh context, not an assertion that the browser’s known bulk-11 behavior is fixed.
- [Sample](EXAMPLE.json) was actually downloaded at width 390 after moving one step above the minimum for the 72%/72% marginals. The command above correctly reports probability weights on a denominator of 625 and joint numerator 276. The SHA-256 manifest covers the code, sample, evidence and standalone HTML.

To repeat the complete audit in a fresh directory, first check or rebuild from the pinned sealed HTML, then use locally installed Playwright and Chromium. The last argument of capture.cjs is the archived DOWNLOADS.csv from the prior audit. The checker alone needs no browser or archived input.

```sh
sha256sum -c SHA256SUMS
python -I build.py /path/to/sealed/viewer-route-dependence.html rebuilt.html
cmp viewer.html rebuilt.html
CHROMIUM_PATH=/path/to/chromium node capture.cjs viewer.html downloads ../route_export_replay/DOWNLOADS.csv
python -B test.py downloads | cmp VERIFICATION.txt -
```

This companion preserves the pinned route-dependence plans and displayed formulas. It is not a change to the current manuscript package or the participant system. No participant data, actual deliveries, FEMA outcomes, or FY2025 records were used.
