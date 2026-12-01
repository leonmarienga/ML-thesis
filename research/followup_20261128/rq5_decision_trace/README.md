# RQ5 fictional dispatch trace

Open **index.html** directly in a browser. Pick **Assisted script** and select **Next phase** to step through the evidence cutoff, initial commitment, optimizer recommendation, coded override, and selected dispatch. The excluded-evidence audit becomes available only after the final phase. Switching arms resets the view. The unaided replay never shows a recommendation; the automated replay has no unaided/assisted draft or override.

This is a fixed **fictional** case with no input forms, participant data, persistence, network dependency, protected outcome, trained model, or live dispatch. The browser's document contains the scripted traces for inspection and is not a security boundary or evidence of participant blinding. The replay is separate from the read-only thesis research viewer and from any study application.

## What the trace demonstrates

1. All arms use the same fixed evidence cutoff of **2030-01-15 12:00 UTC**, known case variables and a byte-equivalent input SHA-256. The timely source exactly at cutoff is eligible. A reopening plan is not verified route state; a later report and a report with an unverified availability time are not decision inputs. The audit lists why these records were excluded, without revealing their values or updating the decision. Missing eligible evidence or an ambiguous equal-clock eligible record blocks a trace.
2. The recommendation and override are distinct. The automated and assisted runs call the exact same bounded **integer optimization** comparator on the fixed case; it is not a learned model. The assisted initial script is committed before the recommender is called in the CLI progression. The selected override reallocates a kit to the designated fictional shelter priority. That reason is a scripted preference, not an updated source or a human observation.
3. The independent arms are not sequences with shared budgets. Each arm uses the same fixed constraints and is scored by the same candidate scorer. Changing the scripted assisted override leaves the other arms and the assisted pre-override stages untouched.

| Arm | Shipment to East bank, Shelter hill, Island | Score: minimum coverage | Weighted service units delivered |
| --- | --- | ---: | ---: |
| Unaided script | 3, 2, 0 | 0 | 4.50 |
| Automated comparator | 3, 3, 0 | 0 | 5.25 |
| Assisted script, after override | 2, 4, 0 | 0 | 5.00 |

All three choices are feasible in this fixture. Island has positive demand and no available route, so the least-served zone remains zero for every feasible choice. The absolute quantities are fictional. The numerical differences illustrate why these endpoints are not interchangeable; they do not estimate an effect of advice, assistance, or any logistical policy.

## Reproduce and verify

Use Python 3.10+ for the standard-library CLI/build. The browser-ready HTML is self-contained. The editable builder and CLI expect two exact Python sources from the neighboring candidate common scorer directory. Default folder names: local `rq5-decision-trace/../rq5-common-score`; GitHub `rq5_decision_trace/../rq5_common_score`. For another layout, give an explicit `--dependencies DIR` to the CLI and builder. Both sources are byte-checked before execution:

- [score_dispatch.py, commit 0692774b](https://github.com/leonmarienga/ML-thesis/blob/0692774b2603dd2d608f1bfdead67d78efa1651f/research/followup_20261128/rq5_common_score/score_dispatch.py), Git blob `473dd01760a5d1dc8f5ea433461aa82081f9a2ea`.
- [dp_comparator.py, commit 514ddba0](https://github.com/leonmarienga/ML-thesis/blob/514ddba0cfac4f7e923de66a4c108453d99f7ac5/research/followup_20261128/rq5_common_score/dp_comparator.py), Git blob `086dc374f9f8a03b7b9bc582048e360975687fa0`.

```sh
python -I -S trace.py --arm assisted --through 2  # stop before optimizer runs
python -I -S trace.py --arm assisted --review-exclusions
python -I -S trace.py --arm unaided
python -I -S build_viewer.py reproduced.html
cmp reproduced.html index.html
python -I -S test_trace.py | cmp - checks.json
sha256sum -c SHA256SUMS
```

This run used CPython 3.12.14 and Node 24.22.3, including a fresh staged underscore-layout test. The real CLI passed ten phase prefixes, no-advice and no-cross-arm state mutations, late/planned/untimed evidence substitutions, missing and ambiguous records, dependency tamper rejection, and deterministic HTML rebuild. The generated HTML's JavaScript ran against a test DOM; the local browser launcher lacked a binary, so no browser-specific keyboard/focus/layout, assistive-technology, or usability claim is made.

**Still open before any participant exercise:** supervisor/ethics/data-handling decision; approved scenario bank and randomization; study-side access control, recording, withdrawal and immutable commit-before-reveal; actual browser and accessibility acceptance; independent operational validation. This example verifies neither human effects nor a complete study system.
