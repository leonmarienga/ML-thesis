# Review questions the software must keep separate

This application component serves *historical aggregate* evidence, not an operational forecast. The three rows are the same 376 FY2019–24 archived declarations (13 at or above USD 50M in 11 of 325 retrospectively linked episodes).

| Arm | Argmax: hits / alerts | Equal retrospective quota: hits / alerts | Distinct episodes at quota | Direct episode hits | Any-member episode hits |
| --- | ---: | ---: | ---: | ---: | ---: |
| fixed_metadata_purged_forward | 10/45 | 11/40 | 31 | 9/11 | 10/11 |
| T0_action_proxy | 10/44 | 11/40 | 30 | 9/11 | 10/11 |
| T72_action_proxy | 9/23 | 13/40 | 33 | 11/11 | 11/11 |

- **Exact class accuracy** is the share on the six-band diagonal. It is not recall at USD 50M. For the metadata and +72-hour actions proxy arms it is 173/376 and 241/376 respectively.
- **Alert precision** is hits divided by alerts; **recall** is hits divided by the number of real positives. In the first two numeric columns above, neither expression is universally recall: the denominator shown is the alert count, and recall always uses 13 there. At unchanged declaration review quota, the +72-hour proxy finds two extra high-obligation declarations. Under the argmax rule it finds one fewer while alerting on many fewer declarations. Neither comparison is an operational timing result.
- **Episode credit** is different again. Direct credit requires alerting on a high-obligation member; broad credit only requires alerting on some member of a retrospectively identified positive episode. Forty declaration alerts are not forty distinct episodes, and an episode denominator of 11 is not the declaration denominator of 13.
- **Dollar error comparisons** require the same reporting basis. The matched band-count sensitivity panel is a separate experiment with a dollar-prediction cutoff, not the argmax or fixed-quota policies, even though held counts match. Its fixed-six arm is not the original six-band system.
- **Frozen Track A** is displayed separately as 830/912 (91.01%) historical outcome-conditioned; do not rank it against the forward cohort or infer its matrix. An 80% target line is not a confidence bound or independent certification. Missing R², precision, recall or support should stay missing, not become zero.

Primary artifact receipts: [classification seed](../openfema_evaluation_seed/REPORT.md), [band-count seed](../openfema_evaluation_seed/BAND_COUNT_PANEL.md), [fixed workload](../../funding_rl/timing_equal_review_budget/REPORT.md), [episode credits](../../funding_rl/timing_episode_review/REPORT.md). The table is a reviewer guide, not an instruction to synthesize missing data or join underlying rows. These aggregates contain no FY2025 outcomes.
