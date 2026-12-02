# Offline route-dependence panel for thesis review

Open `viewer.html` directly in a browser. This is a self-contained synthetic RQ4 example, not a live route tool. Select one of four fixed marginal route-open probability pairs and vary the joint opening probability with the slider or three presets. The view shows the resulting four state probabilities, the two fixed dispatch decisions and their expected and worst-case service metrics. Download the current fictional comparison as JSON. There is no server, participant logging, network request on load, or use of historical outcomes.

Start at 72% / 72%. At the lowest feasible joint opening chance (44%), the protected plan gives 24.4% expected least-zone coverage versus 22% for the independent plan. At the highest (72%), the scores are 27.2% and 36%, respectively. The expected total for each plan is invariant over this slider, but differs between the plans. A separate floor shows the smallest realized service share under the fixture; it is not an empirical guarantee.

## Rebuild and browser check

The [exact experiment report and data](https://github.com/leonmarienga/ML-thesis/tree/96db84bff3f642eee52efbfea56a720f00f4e6ef/research/synthetic/route_dependence) document the fixture. Use its `results.csv`:

```sh
python -I -B build.py results.csv /tmp/rebuilt-viewer.html
cmp viewer.html /tmp/rebuilt-viewer.html
node check_browser.cjs viewer.html results.csv /path/to/chromium
```

The generator pins the archived CSV's SHA-256 and preserves both policies' decisions across the three fixed coupling anchors. Browser calculations use exact integer state weights with denominator 625; display/export metric percentages are floating-point. The actual offline viewer on Linux Chromium 158.0.8127.0 and Playwright 1.62.1 matched all 24 archived policy/coupling rows within 1e−9 percentage points. It was tested at 1180, 390 and 320 CSS pixels, with the assumptions expanded, and Home/End/arrow slider controls. Twelve JSON exports were verified across four fresh pages (three per fixture). A single-page burst of more than ten exports stalled in this browser configuration; bulk export is not supported. No external requests or page errors were observed in the passing run. Tests do not cover mobile engines, assistive software, external links, or real usage.

This panel is an independently runnable supplement. It does not replace the existing allocation viewer, does not modify the 48-page review ZIP, and does not change the validation status of the decision-support system or any historical model.
