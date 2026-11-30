# Historical road rules, fictional relief request: I-40 gorge

This is a separately versioned, offline reviewer prototype extension. It does not publish a live site or change the fixed supervisor package. It is an illustration of constraint representation, not a dispatch tool, causal study or observed aid result.

| Reported snapshot | Standard 18-wheeler (east and west) | Wide load (east and west) |
| --- | --- | --- |
| Initial closure after Hurricane Helene, September 2024 | Blocked | Blocked |
| Temporary reopening on March 1, 2025 | Eligible under published restrictions | Blocked |
| Reclosure reported June 19, after June 18 flooding and slide | Blocked | Blocked |

The [NCDOT reopening plan](https://www.ncdot.gov/news/press-releases/Pages/2025/2025-02-26-i-40-reopens-unusual-conditions.aspx) documents initial closure, lane constraints, the North Carolina 35 mph limit, and the listed freight restrictions. The [June 3 NCDOT retrospective notice](https://www.ncdot.gov/news/press-releases/Pages/2025/2025-06-03-ncdot-selects-sites-rebuild-I-40-helene.aspx) confirms the March 1 opening. The [June 19 TDOT notice](https://www.tn.gov/tdot/news/2025/6/19/weekly-east-tennessee-construction-report-for-june-19-25--2025.html) documents both directional closures, eastbound at TN mile marker 447 and westbound at NC mile marker 7, with duration presented as an estimate. Selection is by snapshot, not by assuming continuous dates or imputing transition hours. There is no measured capacity, travel time, alternative-route eligibility, delivery or service evidence. An unspecified vehicle or phase can never return eligible.

## Replay and validation

Start from the [pinned reviewer HTML](https://github.com/leonmarienga/ML-thesis/blob/b346c2a7d467d0b1cce14a3870e55a932c81f94b/research/submission_review/decision_support_v2/index.html). Retrieve the file bytes rather than the GitHub webpage. With Python 3 and Node 24:

```sh
python build_i40.py upstream.html viewer-i40.html
node verify_i40.cjs upstream.html viewer-i40.html
python verify_browser.py upstream.html viewer-i40.html /path/to/pinned/chromium qa-local
```

The builder checks the source SHA-256. Two builds match, with output SHA-256 `79267249b7ef9d1375ca72dac3a19a184ad32964864b6efcba9cad5732d5c8e0`. Removing the exact three insertions recovers all original viewer bytes, including the embedded model and scenario summaries. The mounted panel script exercised 24 phase/class/direction combinations and three invalid-input guards using the actual built HTML script in a Node document adapter. Native controls are associated with visible labels; the output uses a status region. Native Chromium verification then used the pinned binary from @sparticuz/chromium 158.0.0 with Python Playwright 1.62.0. Opened the file offline at 1000×900 and 390×844, interacted through the keyboard and the control APIs, checked all 24 combinations per viewport and kept the original score and scripted-veto row text unchanged. There were no page errors, outbound request attempts or horizontal overflow. Keyboard verification includes navigating from the section link into the panel, changing the state and vehicle selections, and expanding the source disclosures. Inspected both captures and shortened dropdown labels to keep the dates visible on desktop. Functional results reproduced in two fresh runs; one raster hash differed. This is not screen-reader or human-participant validation. The previously captured original viewer and its scientific metrics are unchanged.

For Chapters 4–5: this case illustrates how public access notices can constrain a fictional action without measuring service. An undifferentiated open/closed input cannot represent standard truck and wide-load eligibility simultaneously during the temporary reopening, and a model that assumes access can only improve would miss the reclosure. This construction is a logic test, not evidence that the prototype improved operational decisions.
