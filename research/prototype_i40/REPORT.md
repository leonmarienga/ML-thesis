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
```

The builder checks the source SHA-256. Two builds match, with output SHA-256 `0860f28cf744802bf42bbb7e4741a9c131e5dea03bd1546bb659cb66ee805722`. Removing the exact three insertions recovers all original viewer bytes, including the embedded model and scenario summaries. The mounted panel script exercised 24 phase/class/direction combinations and three invalid-input guards using the actual built HTML script in a Node document adapter. Native controls are associated with visible labels; the output uses a status region. The system Chromium wrapper has no installed binary in this workspace, so no browser/keyboard or screen-reader verification of this new panel is claimed. The previously captured original viewer and its scientific metrics are unchanged.

For Chapters 4–5: this case illustrates how public access notices can constrain a fictional action without measuring service. An undifferentiated open/closed input cannot represent standard truck and wide-load eligibility simultaneously during the temporary reopening, and a model that assumes access can only improve would miss the reclosure. This construction is a logic test, not evidence that the prototype improved operational decisions.
