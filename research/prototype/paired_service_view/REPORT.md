# Offline prototype: complete household service

Open [Viewer.html](Viewer.html) in a browser from a saved local copy. Change handling slots and extra kit overhead to compare balanced delivery volume, the guaranteed complete-service floor, and the possible floor. The page shows the proposed zone plans, the total items, and the minimum across both zones. The worse-performing zone may differ by metric and plan. It also lists the best attainable tradeoffs and downloads the displayed result as structured JSON. All cases are fictional. There are no input fields for names or recipients, and no network, persistent state, or deployment.

The default (8 slots, 1 extra per kit) makes the distinction visible: the unit plan delivers 8 items with no guaranteed complete pair; the guarantee-directed plan delivers 7 items and guarantees at least 1 pair out of 4 households per zone. A different loose plan can possibly supply 2 of 4 per zone but guarantees none. These are logical extremes under the model, not probabilities. The screen is a viewer of the pinned [previously tested experiment](https://github.com/leonmarienga/ML-thesis/tree/ceaa6be61a934680defa45e34a59b2d2849868bd/research/synthetic/paired_household_service), not a new optimizer, human study, or measurement of humanitarian impact. The sealed author review package is unchanged.

## Build and verification

From the directory with these files, at a checkout containing the pinned fixture:

```sh
fixture=../../synthetic/paired_household_service/results.json
python -IB build.py "$fixture" Viewer.rebuilt.html
cmp Viewer.html Viewer.rebuilt.html
python -B check_browser.py "$fixture" Viewer.rebuilt.html
```

The browser test needs Python Playwright and an installed Chromium; set `THESIS_CHROMIUM` to use an already-installed alternative. The first system wrapper had no executable behind it; the test then succeeded with the previously verified thesis Chromium 158.0.8127.0 runtime. [Test receipt](CHECK.txt): 42 scenario views and actual local file downloads in 1280 × 850 and 360 × 740 Chromium contexts, 630 numeric readbacks, all export fields compared with the pinned fixture, keyboard select interaction, no viewport overflow, two rejected impossible UI states, no page errors and no remote requests. Two builds matched byte for byte; an altered input was rejected. SHA-256 of Viewer.html: `1fbfe631af15d5b9c02a2881cd793e23dd9bd8539513f61bd47cbd2636029d35`. Screen readers, Safari and native mobile browsers were not tested.
