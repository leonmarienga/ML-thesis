# Can the sealed allocation demo's JSON be reviewed without the interface?

The [route-dependence viewer](../../followup_20261128/route_dependence_viewer/REPORT.md) exports model inputs and displayed numbers consistently. Its sealed JSON is **not self-contained for independent re-scoring**: it includes a probability denominator (625), but does not encode the two zone demands, stock, unit costs, protected cap, or full interpretation of the coverage measures. Those live in the HTML and experiment. A reviewer could mistake the probability denominator for a service denominator or preserve only aggregate percentages. This is a portability limitation, not a discrepancy in the displayed values.

## Browser and independent replay checks

- Tested the exact file called `viewer-route-dependence.html` in the sealed [Evidence Units and Validation package](../../manuscript_hydrology/evidence_units_revision/release/REPORT.md), byte SHA-256 `1516cbebdd6040838bc417b407849196b97b6beb5656f4e54fe54dc753710d01`. Linux Chromium 158.0.8127.0 at 1180 and 390 CSS px, offline: 24 actual download events per run, covering four parameter sets and all three presets at both widths. Display and download agreed to half a last displayed decimal. A separate fractional scorer matched all six metrics for both plans on each download using the original published fixture assumptions (288 comparisons per run).
- Payloads match across viewports and repeated runs; 12 distinct preset digests are in `DOWNLOADS.csv`. No HTTP(S) requests or page errors. The previously documented limitation of more than ten consecutive exports in one page reappeared: an 11th bulk event timed out. Passing checks used a fresh page context per parameter set, not a claim that bulk export works.
- The [unaltered browser example](EXAMPLE_NATIVE.json), [local fixture manifest](FIXTURE.json), and [sample checker](sample_check.py) now replay the selected sample without the HTML, archived result table, or network. The manifest specifies the two site-level denominators and stock semantics; the checker binds this exact manifest and native sample by SHA-256. A changed demand in the manifest and a one-byte change to the sample were each refused. The sidecar is deliberately for this exact archived example; it is not built into the viewer and does not attest arbitrary slider exports.

Run `python -I -B sample_check.py` for the portable example. To repeat the broader audit, use Playwright and Chromium's local executable (configure `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` when nondefault) and a fresh working output path:

```sh
node capture.cjs /path/to/viewer-route-dependence.html exports
python -I -B verify.py exports | cmp DOWNLOADS.csv -
```

For future release, include an explicit assessment unit, demand per site, supply and calculation semantics directly in versioned exports. Show least-site coverage alongside district or aggregate scores when appropriate. No sealed viewer, manuscript binaries, real deliveries, participant inputs, financial outcomes or FY2025 records changed.
