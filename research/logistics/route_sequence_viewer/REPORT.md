# Offline two-truck delivery replay (RQ4)

Download [VIEWER.html](VIEWER.html) and open it locally (JavaScript enabled). Compare two fixed plans in the same road scenario; file:// is supported and no server, account, participant data, or network is needed. The viewer displays the original simulated ledger. It does not score new inputs, plan a dispatch, or add field validation to the study.

A short reviewer walkthrough:
1. On nominal roads compare Direct · nominal-service with Flexible · nominal-service. Both complete eight crates; flexible raises least-served coverage from 50% to 75% and reduces drive ticks from 28 to 23, but gives one fewer crate to C.
2. Select Held: AB closed from tick 4. Flexible reaches the closure at the inclusive departure cutoff and misses all three planned B crates, while retaining two already unloaded at A.
3. Select Held: D→B +5 ticks. The direct nominal truck still reaches B, but unloading completes at 19 after B’s deadline 14 and its return is late at 24. The direct design-robust plan’s dedicated departure meets B’s deadline but assigns nothing to A. “Robust” refers only to the three design conditions.
4. Select Held: B→D closed from tick 6. The return is blocked, but crates already unloaded on time at B still count. Shorter recorded driving under interruption is not a demonstrated efficiency gain.

## Reproduce
From this directory, with Python 3, Node, Playwright and Chromium:
```sh
sha256sum -c SHA256SUMS
python3 -I -B build.py ../route_sequence_deadlines/RESULTS.json /tmp/rq4-viewer.html
cmp VIEWER.html /tmp/rq4-viewer.html
CHROMIUM=/path/to/chromium PLAYWRIGHT_MODULE=/path/to/playwright   node verify_viewer.cjs VIEWER.html ../route_sequence_deadlines/RESULTS.json | cmp VERIFICATION.txt -
```

A clean rebuild was byte-identical. The builder refused a one-byte addition with no output. The Chromium test loaded the generated file offline and compared 72 rendered panels per viewport across both selectors, all four plans, and all nine contexts. At 1180px and 390px it matched all leg tuples, published metrics, zone denominators, and truck dispositions against the pinned JSON, with no overflow, page errors, or external requests. It explicitly checked the blocked outbound, late unload/return, and blocked final return cases. This is implementation and display verification, not independent field or human validation. No edits to the earlier model, fiscal records, frozen Track A or the 84-page review archive.
