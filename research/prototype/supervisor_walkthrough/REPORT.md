# Offline supervisor walkthrough

A single entry point ties the review material together in four stops: verify historical hazard evidence, interpret historical FEMA obligation estimates, compare explicitly fictional logistics policies, and rehearse a proposed advice study. The launcher has no JavaScript, accounts or inputs. It does not pass any data from an archive or model into a simulated policy or participant workflow. All six interactive demo files and the reader are copied byte-for-byte from the [pinned 64-page review edition](https://github.com/leonmarienga/ML-thesis/blob/7374fb95b311f2533a6c619c8268fc053490dd00/research/manuscript_hydrology/clock_control_revision/release/REPORT.md). The separate review edition is unchanged.

## Checks

- At 1180, 390 and 320 pixels, the launcher passed keyboard skip navigation and all eight link-and-return tests. The six demo exercises verified cutoff and review-mode changes, the obligation interval control, opening dependence, service thresholds, reserve objectives, and the fictional study phase controls. The [browser receipt](BROWSER.json) records no page errors or network requests during those checks and no whole-page horizontal overflow on the launcher. The launch links also worked with JavaScript disabled. Demos themselves require JavaScript for controls.
- Nine payloads passed clean extraction checks; two reproducible constructions matched. The 607,110-byte [archive identity](ARCHIVE.txt) is SHA-256 `e9c6e7c305a18cab802670ee194c234a4307dcc138cb631aabe7bf81af1e4d02`. This is a standalone companion, not the full technical review edition.
- This is navigation and demo verification, not new scientific or user-study evidence. No claim is made about original public receipt, prospective accuracy, relief effectiveness, study treatment effects or production readiness. Track A and the FY2025 outcome embargo were unchanged.

## Rebuild with the sealed review edition

```sh
python -B -I -S stage.py "Thesis Warning Clock and Gauge Evidence.zip" demo-stage
python -B -I -S seal.py demo-stage "Thesis Supervisor Walkthrough.zip"
unzip -q "Thesis Supervisor Walkthrough.zip" -d clean-demo
(cd clean-demo; sha256sum -c SHA256SUMS)
node test.cjs clean-demo
```

The optional environment variables `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` select Playwright Core and the Chromium executable. The browser test starts from the file an examiner will actually open. Source URLs inside the demos may require network access if deliberately opened.
