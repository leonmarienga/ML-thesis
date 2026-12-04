# Reserve Placement Lab: offline RQ4 prototype module

Open `reserve-explorer.html` directly in a local browser. Start at the independence scenario (25% joint surge probability) and raise the joint probability to 35%. The minimum-expected-loss choice changes from four units in the shared depot to five tied all-local splits. The two local risks stay at 50%. The table keeps every tied placement and shows its exact expected unmet demand, severe-unmet probability and regret in the selected scenario. Switch to worst-case loss or worst-case regret to see choices that are fixed across the scenario selector's discrete law range. This is a companion module, not a modification to the sealed review ZIP or a live deployment.

Charts show only the two labeled representative curves; the complete table retains all 15 plans. The app uses archived selections rather than optimizing in the browser. The scenario probabilities are constructed. The worked zone-level example separates all-local aggregate ties from fairness; no general fairness computation or real dispatch recommendation is implied.

## Evidence and verification

The [locked joint-surge experiment](../../synthetic/joint_reserve/REPORT.md) generated the two pinned source CSVs at checkpoint `9ee6e03ca575539f9a20c7f5779204ac3ee4453b`. `build.py` checks both SHA-256 values before reading rows and embeds data locally. To rebuild from this directory:

```sh
python build.py ../../synthetic/joint_reserve /tmp/reserve-explorer.html
cmp reserve-explorer.html /tmp/reserve-explorer.html
# Set CHROMIUM_PATH to a tested Chromium binary; playwright-core is a test dependency.
node check_browser.cjs /tmp/reserve-explorer.html ../../synthetic/joint_reserve
```

At 1180, 390 and 320 pixels, offline Chromium checked all 21 law choices × three objectives: 189 states and 2,835 rendered placement comparisons against independent CSV reads. Keyboard selection and the collapsed plan table worked; no clipping by document width, page errors or external requests. The mobile layout was visually inspected; the comparison prose was revised to disambiguate a stock split from its units unmet. Byte-for-byte restart passed and a one-byte modified policy CSV was refused. No personal inputs or telemetry, operations, participant evidence, Track A changes or FY2025 accesses.
