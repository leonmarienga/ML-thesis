# Offline observation-vintage guard for Montpelier

Open [viewer.html](viewer.html) as a local file. This is a new companion to the [Nashville–Nyando comparator](../evidence_comparator/REPORT.md), not a replacement for the delivered research demos or a live data system.

- **Archive comparison** keeps five published labels visible against four approved USGS sample keys. It preserves 20.58 ft printed versus 20.65 ft approved at 09:45 UTC, and 21.2 ft printed versus 21.07 ft approved at 13:45 UTC as distinct cases. It compares the warning at its own printed precision, without overriding either value.
- **Available by cutoff** exercises the [formal gate](CONTRACT.md) at the two guidance issue minutes and the later graph time. At the July 11 07:55 UTC issue, the 09:45 UTC FEMA overlay is too late. At 10:46 UTC, the overlay is no longer in the future but is still not the source observation version. Even the earlier guidance value does not enter a decision feature without receipt evidence for the exact version and recipient. No authentic case gives a decision recommendation.

The compiler derives the values and timing from four [pinned source files](SOURCES.tsv), avoiding manual re-entry. The browser's rows are display copies, not an access boundary; the local file contains all archival values. The gate does not authenticate an event log or turn the synthetic success fixture into real receipt evidence. It refuses ambiguous qualifying candidates instead of picking a winner by recency.

## Reproduction

The positional input order follows SOURCES.tsv. Use Python, Node and the scoped [Chromium/Playwright versions](ENVIRONMENT.txt). Only the optional source links leave the page; no network is needed to use the viewer.

```sh
python -B -I -S build.py GUIDANCE.json STAGE.json FEMA.tsv AAR.tsv rebuilt.html | cmp BUILD_SHA256.txt
cmp rebuilt.html viewer.html
node test_gate.cjs | cmp GATE_CHECK.json
CHROMIUM_PATH=/path/to/chromium PLAYWRIGHT_MODULE=/path/to/playwright-core node test.cjs rebuilt.html | cmp BROWSER_CHECK.json
```

A separate clean staging directory matched the HTML and receipts. One appended source byte failed closed before output. The gate suite checked 23 test inputs and three feature-resolution outcomes, including all synthetic pass cases, cutoff equality, unknown/incorrect clocks and same-value different-version rejection. The browser test exercised three cutoffs at each of 320, 390 and 1180 pixels, archive switches, keyboard mode/expansion, no overflow and no page errors or attempted requests. Desktop and mobile screenshots were visually checked; this is not a complete accessibility test. No prediction, field effect, live deployment, participant data, model change or FY2025 outcome entered this work. Frozen Track A and the sealed review package are unchanged.
