# OpenFEMA comparison viewer (offline prototype)

Open [Viewer.html](Viewer.html) in a supported browser. The single file has self-contained styles, script, and verified aggregate data. It fetches nothing on load; the optional source links require internet access. No website was deployed.

The comparison selector separates six views: declaration vs. +72-hour timing, equal retrospective review effort (40 reviews per arm across all years), variable argmax workload, matched dollar ranking, predicted-dollar alert workload and same-clock metadata ablation. The metric selector distinguishes exact six-band accuracy, band-specific recall/precision/F1, binary ≥$50M recall/precision and dollar errors. Recall charts start at an adjustable 80% goal, not a confidence bound. Unsupported metrics display “Not available”, including R² in the band-count study and precision when an arm issued no alerts. Historical Track A (830/912, 91.01%) stays outside comparisons.

## Rebuild and check

From this directory, with the repository’s pinned evidence and comparison guard:

```sh
node build.mjs rebuilt.html
cmp Viewer.html rebuilt.html
node --test smoke.mjs
# Optional real-browser checks (requires Python Playwright and Chromium at /usr/bin/chromium):
python smoke.py
```

The builder accepts no arbitrary datasets or arm comparisons. It loads the same three digest-pinned aggregate files as the guard and calls its comparison logic for all displayed comparisons. The renderer cannot rank a different set of records. It does not ingest observation-level records or any FY2025 outcomes.

Verified: deterministic byte-for-byte rebuild and four Node smoke tests exercised the actual embedded renderer against a minimal test DOM. They confirmed exact numerator/denominator readbacks, the recall goal event, matched dollar ordering, fixed versus varying workloads, historical separation, and that missing metrics are not zeros. The optional browser QA script covers the same flows and width/overflow checks at 360 and 1280 px. A real browser run could not be completed here: the local Chromium launcher has no browser executable, and the managed browser does not allow local file URLs. No actual layout or rendering check is claimed. Browser QA, user CSV intake and private hosting remain outstanding.
