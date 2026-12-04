# First target-blind algorithmic comparator for the RQ5 tabletop

A new offline allocator computes plans from the visible fictional route, stock and arrival band. This is a candidate algorithmic comparator, not a trained AI model, a behavioral evaluation, an active dispatch service or deployment. It can replace the scripted stand-in in a later **separately versioned** rehearsal. No live participants, real cases, protected funding labels, Track A files or review release were touched.

## Results

| Card set | RED shipments (west, east) | Interval policy minus point policy: mean least-zone coverage over three packets | Total weighted delivery |
|---|---|---|---|
| Null control | Both (2, 3) | 27 ties | 27 ties |
| Wider east arrival band | Interval (1, 4); point (2, 3) | 9 better / 18 worse / 0 tied; differences +1.04 to −8.33 percentage points | 0 better / 18 worse / 9 tied; differences −0.625 to 0 units |

The illustration uses 27 enumerated paths, but only three different RED realizations; each recurs nine times. **These are not 27 independent examples or population win rates.** BLUE has a closed east route and both send their three remaining units west; GREEN has no available stock. Zero least-zone coverage at BLUE does not mean zero delivery. At RED, the interval policy raises the within-band worst-case least-zone coverage from 9.375% to 12.5%; on the specific outside-band west blackout it has the same zero floor as point but delivers one more unit east. It does not establish general out-of-band protection. Sending the same units early is an intentional consequence of myopic dispatch, not evidence about optimal stock reservation. The contrast widened one band on purpose after the original card tied in a smoke check. Results demonstrate a trade-off, not comparative model skill or operational efficacy.

## Verification and limitations

- The decision API never receives realized arrivals or future planning cards. The current card and outgoing ledger are the only state. Plans are fixed before enumeration; the unchanged common scorer evaluates each plan under the realized arrival vector. Both policies share the upper-band feasibility guard, exact rational scoring and tie-breaks.
- The parallel Python verifier uses elementary integer constraints and cross-products without importing either planner or scorer. It independently checked all **336 packet receipts** over both files, including stress, and checked exact path completeness, stock depletion, paired score counts and provenance. Four boundary unit tests cover realization injection, reversed band, future-card invariance, and closed routes/empty stock.
- Original scorer is a byte-exact copy of the common RQ5 evaluator from [the prior replay](https://github.com/leonmarienga/ML-thesis/blob/0c0be14af82bc01d12db47c58181e15c50c8af73/research/followup_20261128/rq5_arm_replay/score_dispatch.py); Git blob `473dd01760a5d1dc8f5ea433461aa82081f9a2ea` is checked before the experiment. Realistic uncertainty calibration, scarcity across decisions, alternate multiple-commodity cases, and governance for human-only/hybrid comparability are still open. No ethics approval, participant data or causal comparison is implied.

From a fresh copy, Python 3.12 with no extra dependencies and gzip:
```sh
sha256sum -c SHA256SUMS
python -B -m unittest -v test_policy
python -B run.py | gzip -n | cmp - RECEIPT.json.gz
python -B run.py cards-null.json | gzip -n | cmp - NULL-RECEIPT.json.gz
python -B -I verify.py | cmp - CHECK.json
```
