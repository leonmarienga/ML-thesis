# Reviewer workflow check: dispatch scores in the sealed offline prototype

The [sealed T33 package](https://github.com/leonmarienga/ML-thesis/blob/079c0a0b0335137484f1f48ad33b6e5b4c1e4e66/research/manuscript_hydrology/record_range_revision/release/REPORT.md) already had smoke tests and a separate archival notebook. This audit starts from the actual reviewer launcher, follows the link to the fictional dispatch trace, and checks the selected plans and scores against independent arithmetic. It reads only the visible browser text and does not import the prototype scorer or optimizer.

| Replay arm | Selected kits: East bank / Shelter hill / Island | Least-served fraction | Weighted in-horizon service units |
| --- | --- | ---: | ---: |
| Unaided script | 3 / 2 / 0 | 0 | 4.50 |
| Assisted script | 2 / 4 / 0 | 0 | 5.00 |
| Automated comparator | 3 / 3 / 0 | 0 | 5.25 |

All six displayed scores (three arms at each of 1180 and 390 CSS px) matched exact rational arithmetic. The Island's two-kit requirement remains in the denominator despite its closed route; zero minimum coverage is not a scoring malfunction. Shelter hill receives 75% of dispatched units within the fictional horizon, so the assisted script sends the same six kits as the optimizer but yields 0.25 fewer service units while prioritizing the shelter. Enumerating the 19 feasible single-commodity plans gives one optimizer tie-break winner: 3 / 3 / 0. This verifies the packaged example, not the superiority of an autonomous or assisted policy across scenarios.

At both widths the unaided timeline never showed a recommendation; the assisted initial commitment preceded its recommendation and override. Excluded evidence was not shown in the reviewer audit until the final phase and explicit reveal; restart cleared that audit. Phase gating here governs display only. The source remains inspectable and this does not establish real participant blinding, authorization, service receipt, independent model performance or a treatment effect.

## Reproduce

Use the exact T33 ZIP and the Chromium executable pinned in `capture.py`. The tested environment was Python 3.12, Playwright 1.62.0 and Chromium 158.0.8127.0. The capture opens the two required archive members together in a fresh temporary directory. The independent reconciliation uses only Python's standard library.

```sh
sha256sum -c SHA256SUMS
python -I -B capture.py "$ARCHIVE" "$CHROMIUM" > fresh.json
cmp fresh.json CAPTURE.json
python -I -B reconcile.py fresh.json | cmp - RESULTS.json
```

Two independent browser executions matched the exact captured text. A receipt with the assisted score altered from 5 to 6 was refused. No remote browser requests, JavaScript errors or horizontal overflow were observed in the fixed workflows. No sealed artifacts, notebooks, financial records, participants, frozen Track A or FY2025 records changed.
