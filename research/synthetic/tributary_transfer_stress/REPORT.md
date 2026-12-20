# Synthetic tributary and travel-time sensitivity: results

The fixed scale-1.2 transfer beat both persistence and downstream-only trend in **18 of 21 distinct fictional worlds** at the locked 3-hour horizon and 1-hour observation delay. Wins by mainstem lag: 7/7 (1 h), 7/7 (3 h), 4/7 (6 h). By tributary amplitude: 2/3 (0), 8/9 (50), 8/9 (100). Thus the proposed stress does not show a monotone amplitude effect. A late tributary with 6-hour mainstem lag and amplitude 100 produced MAE 30.163 versus 27.512 for persistence and 22.911 for own trend, even though the transfer scale matched the simulator's mainstem gain.

| Horizon | Delay 0 h | Delay 1 h | Delay 3 h |
| ---: | ---: | ---: | ---: |
| 1 h | 0/21 | 1/21 | 7/21 |
| 3 h | 16/21 | 18/21 | 21/21 |
| 6 h | 19/21 | 19/21 | 17/21 |

A higher win count at greater delay is relative to degraded controls, not evidence for delaying observations. These windows are designed, not independent samples. The table is sensitivity to baselines, artificial pulse alignment, and delays, not a claim about alert timing or operational benefit. Even the gain-matched transfer sometimes loses; no model was fitted or promoted. No inference about actual tributary combination, funding, humanitarian needs, or field effectiveness.

Reproduce from this directory: `python3 run.py > regenerated.csv`; `cmp summary.csv regenerated.csv`; `node verify.js regenerated.csv`. Python produced byte-identical output twice; independent JS recomputed all five scores for 243 configurations (9,963 configuration-time pairs) and checked volume balance, including constant background at negative time. An initial JS parity failure caught the negative-index boundary in the verifier; correcting it to the specified constant pre-pulse background changed no Python output or experiment settings. CSV SHA-256 `ed1f97bd0982c71d328cb938968b18defe17742bed0b657d78c9a8b41555bd3e`. Protocol frozen in the working session before computation, not publicly preregistered. No FY2025 or Track A data accessed.
