# Offline review companion: When the road notice arrives

Open [VIEWER.html](VIEWER.html) as a local file, without a server. The default late-report case separates the decision at t4 from the CLOSED report issued at t3 but not received until t5. Selecting one tick of initial travel delay makes that notice available at the new t5 decision but removes the nominal detour's one-tick timing margin. While the issue-clock diagnostic can seem to recover B in the default case, it uses information the simulated truck has not yet received. The report and hidden road truth are clearly distinguished from what the rule knows.

The viewer shows all sixty pre-existing cases and four policies side by side, including service before the deadline, late B crates, minimum coverage and both trucks' attempted legs. The export carries the four exact rows, scope, pinned source, site ordering and report information usable at the cutoff. It is a replay of a finite design, not a new experiment or a route planner. On-time B service remains 30/60 with always taking AB and 19/60 with the receipt trigger; the matched comparison is 2 wins, 45 ties and 13 losses. These frequencies are not real-world probabilities.

## Build and verify

Use the exact [route-report recourse ledger](https://github.com/leonmarienga/ML-thesis/blob/54abb5d3a8719512cff90ee6303a0a01426ad670/research/logistics/route_report_recourse/RESULTS.json) (SHA-256 `8f2f75b56c0260f1c6595aebb428d07976c80c5474500191aa298cfb2e6d63b8`). The [parent study report](https://github.com/leonmarienga/ML-thesis/blob/54abb5d3a8719512cff90ee6303a0a01426ad670/research/logistics/route_report_recourse/REPORT.md) documents how Python simulation and separate JavaScript arithmetic verified all 240 rows. This viewer does not refit or alter them.

```sh
sha256sum -c SHA256SUMS
python build.py /path/to/RESULTS.json /tmp/receipt-clock-replay.html
cmp VIEWER.html /tmp/receipt-clock-replay.html
CHROMIUM=/path/to/chromium python verify_viewer.py /path/to/RESULTS.json
```

The build needs only Python 3. The optional browser test uses Python Playwright and Chromium. Chromium 158 opened the actual file in an offline browser context at 1180 and 360 pixels. It checked all 120 case/viewport combinations, 480 policy panels, 120 exact export payloads and two actual JSON downloads in separate contexts. Keyboard and collapse controls, disabled navigation limits, no overflow, no page errors, and no external requests were verified. Both default layouts were visually inspected. The earlier test's rapid repeated automatic downloads could time out; the final test separates content equality from actual download behavior. This is not a native Windows/browser matrix or approved study platform. No new package was issued, no participant data was used, and frozen Track A and the FY2025 embargo are untouched.
