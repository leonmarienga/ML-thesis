# Receipt-clock scenario exports: independently replayable v2

The existing [route-dependence export](../route_export_v1/REPORT.md) already supports arbitrary slider positions within its fixed fictional scenario family. This v2 companion addresses a **different** viewer: [the receipt-clock routing example](../route_recourse_viewer/REPORT.md). Its original export carried computed policy traces, but did not provide all inputs needed to rederive leg and service clocks. The new export includes both the selected case and the exact fictional model: site demand and deadlines, vehicle loads, travel and turnaround ticks, allowed report states, road-closure timing and policy keys. It does not change scenario rankings, labels, the ledger or the sealed review package.

Open [viewer.html](viewer.html) locally, select any of the 60 composed cases, and choose **Export replayable scenario (JSON)**. In a fresh folder with the JSON and [check.py](check.py):

```sh
python -I -B check.py EXAMPLE.json
```

The checker uses only the Python standard library. It reconstructs the scenario from its case number, applies the report-receipt rule separately from the intentionally inadmissible issue-clock diagnostic, and computes the routes, interruption, unloading, on-time and late units, drive ticks, and smallest site coverage. It checks the canonical fixture identity and every computed field. Fixture consistency is not a signature, an identity assertion about the exported file's author, actual routing advice, permission to evaluate participants, or evidence of delivery.

**Demonstration:** Case 34 has a closed AB, with the report issued at t3 but not received until t5. The real receipt condition cannot change the t4 choice. The issue-clock diagnostic gives three timely crates at B and 75% minimum coverage under this fiction; the admissible receipt rule delivers none to B. The divergence is exactly the warning in the existing experiment, not a performance improvement.

## Reproduction

Use the [exact base viewer](https://github.com/leonmarienga/ML-thesis/blob/2bd100d4ba448bcaee8006abbc564dcf4f4df275/research/prototype/route_recourse_viewer/VIEWER.html). With the pinned Chromium binary used by the thesis browser tests:

```sh
sha256sum -c SHA256SUMS
python -I -B build.py /path/to/base-viewer.html rebuilt.html
cmp viewer.html rebuilt.html
python -B test_browser.py /path/to/base-viewer.html viewer.html /path/to/chromium fresh-example.json | cmp VERIFICATION.txt -
cmp EXAMPLE.json fresh-example.json
```

Two tests agreed exactly on the example and verification transcript. Both exercise all 60 selected states at 1180 and 390 CSS pixels, independently replay 480 policy rows and match them to the original viewer, and test eight actual local downloads through the keyboard. The captured case replays in a fresh folder without the viewer or a sidecar. The checker refused six inconsistencies in the fixture, receipt clock, case, service, leg clock or diagnostic label. No page errors, outgoing network attempts or horizontal overflow were observed in the tested flows. These checks are not a Windows or browser compatibility matrix. Frozen Track A and all 143 FY2025 outcomes remain untouched.
