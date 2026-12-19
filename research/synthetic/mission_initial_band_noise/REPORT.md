# Initial DFA bands can appear to predict upward and downward moves without any change in work

**Fictional falsification example.** This exact enumeration tests interpretation, not a FEMA model. We fix 21 equally weighted latent amounts on an abstract integer scale (0–20). The mature amount equals the latent amount: work, cost share, scope and accounting need do not change. The first recorded amount differs from the latent amount with equal probability in both directions. A fictional short/low-uncertainty class has errors of ±1 unit; a long/high-uncertainty class has ±3. Both classes have identical true amounts and are equally weighted internally. The seven demonstration bins have width three, with bottom and top clipping. They are **not** the historical seven DFA dollar bands. The “long” label has no empirically calibrated interpretation.

| Initial band | Short: down / same / up | Long: down / same / up |
| ---: | ---: | ---: |
| 1 | 0 / 5 / 1 | 0 / 3 / 3 |
| 2 | 1 / 4 / 1 | 3 / 0 / 3 |
| 3 | 1 / 4 / 1 | 3 / 0 / 3 |
| 4 | 1 / 4 / 1 | 3 / 0 / 3 |
| 5 | 1 / 4 / 1 | 3 / 0 / 3 |
| 6 | 1 / 4 / 1 | 3 / 0 / 3 |
| 7 | 1 / 5 / 0 | 3 / 3 / 0 |
| All | 6 / 30 / 6 | 18 / 6 / 18 |

The long group sees a band move in 36/42 draws (85.7%) versus 12/42 (28.6%) in the short group, exactly three times as often. At the bottom band movements can only be up; at the top they can only be down. Across all initial bands, upward and downward counts are equal within each group; no underlying amount changes. Thus initial reporting uncertainty alone can create different transition rates and directional patterns by starting band. This does not imply initial signed funding is a conventional noisy measurement; staged obligations and documented changes are separate mechanisms and remain real when supported by the records.

## What this changes in the research design

1. Keep separate objectives: predict the **initial signed amount** from inputs available before that action; then predict the **later transition** conditional on that initial amount once it is known. The first model cannot use variables defined at the transition or signs of its eventual direction.
2. Benchmark transitions against no movement and a training-only transition table conditioned on initial band, amount's distance to either threshold, and the milestone age. At day 90 add a baseline using the latest balance actually available; do not assume day-90 movements are installments or treat the balance as an initial feature.
3. Report initial and mature denominators separately, stick to a single maturity rule and keep all related missions in one episode split. Compare predictors against the same roster and report upward, unchanged and downward outcomes separately. Distinguish actual documented changes in work, accounting or policy from estimates and uncertainty. Report signed amount errors alongside band hits so a tiny boundary crossing is not interpreted as a large financial change.
4. When comparing agency, duration or visibility effects, match on pre-existing workload/context and checks for coverage/initial-scale uncertainty. Test predictive contribution, not causation, and compare against the two boundaries. Use only independently dated measurements of attention or mental health, not visibility proxies relabelled as distress.

This analysis helps interpret the [documentary installment check](../../funding_rl/mission_installment_admission/REPORT.md), but does not explain any actual transition, resolve the observed size of the high bands, or admit any new FEMA data.

`node verify.mjs` reproduces [the exact result](result.json). Cross-check the 84 equally weighted state–error combinations by inverting each possible initial reading and recovering the implied latent score; all 42 table cells and both totals agree. No optimization, authentic target, participant data, model promotion, or FY2025 outcomes.
