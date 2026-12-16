# RQ5: Equal case menus and equal time budgets answer different questions

## Fictional design

Compare unaided human, fixed AI-only and hybrid schedules on the same three invented cases. Scores for cases A/B/C are 6/7/7 unaided, 8/4/6 AI-only, and 9/9/8 following completed advice and revision. Each unaided decision (also the hybrid's saved draft) costs two time units; AI-only costs one. A hybrid spends two units to produce the draft, waits for advice that arrives after one or four further units, and needs one more unit to revise. Compare waiting caps of one versus four units. If advice misses the cap, or revision cannot finish by the hard cutoff, the saved draft is used. Deadline equality is allowed. There is one serial worker per arm, the same case order, no parallel drafting, no carryover and no adaptation from outcomes.

Enumerate all six case orders, all eight case-specific vectors of short/long advice delays and five total time budgets. A case without a timely final earns zero *in the stipulated service-utility objective*. This is not an imputation of latent human quality. The summary also reports completed cases and advice-assisted finals separately. These deterministic grid cells share cases and are not independent observations.

## Verified result

| Time budget | Unaided human | AI-only | Hybrid, wait 1 | Hybrid, wait 4 |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 640 | 864 | 368 | 368 |
| 6 | 960 | 864 | 688 | 528 |
| 8 | 960 | 864 | 816 | 600 |
| 10 | 960 | 864 | 1068 | 840 |
| 12 | 960 | 864 | 1104 | 900 |

Totals sum the score across 48 paired scenarios per budget; maximum possible completed-case count is 144 per arm/budget. All fully revised case scores are higher in the fixture, so a fixed-case comparison would favor the revised hybrid. Yet with budget 8, both waits lose on aggregate to the unaided, and the one-unit cap is lower in 36 scenarios and tied in 12. With budget 10, the shorter cap beats the unaided in 42 and ties in six. The longer cap at budget 10 completes *more* revisions (60 versus 54) but *fewer* total cases (108 versus 144) than the shorter cap, and achieves lower total service.

## Implications for the planned study

Predeclare whether the question is quality on a fixed case menu or total timely service under a shared staffing/time constraint. For the latter, retain every assigned case, record time to saved draft, advice availability and revision separately, and report timely coverage and service alongside conditional quality. A human-only second look remains necessary for advice-specific attribution. Different times or an unaided fallback can change the estimand; the constructed results do not calibrate a real waiting cap, test participants, establish field effectiveness or justify promotion. Do not recruit without approval.

## Reproduce

`python3 replay.py > reproduced.json && diff -u results.json reproduced.json && node verify.js`. Python uses remaining-time accounting; Node independently reconstructs absolute completion times. It verifies all aggregates across 240 paired case-order/delay/budget cells and four policy arms (960 scores). No personal data, authentic outcome data, protected results or package modifications.
