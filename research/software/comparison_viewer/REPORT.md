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

The verified builder accepts no arbitrary datasets or arm comparisons. It loads the same three digest-pinned aggregate files as the guard and calls its comparison logic for all displayed comparisons. The renderer cannot rank a different set of records. It does not ingest observation-level records or any FY2025 outcomes.

Verified: deterministic byte-for-byte rebuild and seven Node smoke tests exercised the actual embedded renderer against a minimal test DOM. They confirmed exact numerator/denominator readbacks, the recall goal event, matched dollar ordering, fixed versus varying workloads, historical separation, and that missing metrics are not zeros. The optional browser QA script covers the same flows and width/overflow checks at 360 and 1280 px. A real browser run could not be completed here: the local Chromium launcher has no browser executable, and the managed browser does not allow local file URLs. No actual layout or rendering check is claimed. Browser QA and private hosting remain outstanding.


## Local CSV preview (unverified aggregates only)

Download the [fictional schema example](fixtures/aggregate-demo.csv) or copy this exact header:

```csv
model_label,fy_start,fy_end,n,accuracy,macro_f1,mae_usd,r2
```

- UTF-8; LF or CRLF; optional UTF-8 BOM; 1–100 data rows, at most 64 KiB and 256 characters per data row. CSV double-quoted fields are supported, with no embedded line breaks. No additional columns, case identifiers, original outcomes, or private data.
- Use a short plain model name, inclusive four-digit fiscal-year endpoints in 2010–2024 (start no later than end), and integer cohort size at least 2. Do not put years, dates, or identifiers in model names. Duplicate model and period rows are refused.
- Enter accuracy and macro F1 as proportions in [0,1], MAE as a nonnegative USD amount, and R² as a finite value no greater than one (negative is valid). Use plain decimals and leave missing metrics empty; at least one metric per row is required. The viewer does not infer which classification labels, cutoff or method the uploaded values represent.
- The panel displays source claims as unverified, in file order. It does not recompute, grade or compare imports. Nothing leaves the page, nothing is persisted, and no upload changes the verified panels, goal or cohort. Re-selecting, invalid input, and the Clear preview button discard prior rows, including results from stale asynchronous reads.
- The schema rejects stated FY2025 and later periods; this cannot authenticate a supplied year range or detect records disguised as summaries. Do not select protected inputs. Only fictional aggregate data were used for tests. The optional real-browser script includes valid/invalid import and keyboard clear, but was not executed successfully here.
