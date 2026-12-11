# Fictional peak transfer: instrument saturation versus physical saturation

**Question.** Can training-only observations distinguish a flat physical response from an instrument ceiling? Earlier [runoff transfer work](../runoff_transfer_robust/REPORT.md) stressed changed generating laws. This experiment instead varies observation range and probe placement while holding fictional candidate laws fixed. The [protocol](PROTOCOL.md) was locked before implementation and evaluation (SHA-256 `cec0669fdeed985a4cbb2d768338caabd7cf3e8bba9a0e2c8e3276a80a22b4cf`, Git blob `fe443ccaaee613f9bc7ffc2d8036887d6bf7c172`). No real station, river, historical outcome, or random-sampling inference.

## Findings

All five physical worlds produce the same six readings under the 12-unit instrument ceiling. This includes a rising world, three differently capped physical responses, and a slower upper response omitted from the candidate set. A new wider-range instrument at a **low input** still cannot distinguish the physics. The wider-range **high-input** training probe distinguishes all four included worlds and rejects the omitted one. In the rising world its reading is itself capped; the known cap is sufficient because no other candidate reaches it.

| Calibration design | Compatible-family coverage | Compatible-family ambiguous alerts of 36 | Compatible-family midpoint MAE | Clipped-as-exact fit MAE | Omitted-world coverage on emitted envelopes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Six low-range measurements | 36/36 | 24 | 3.333 | 4.962 | 2/9 |
| Add one wide-range low-input probe | 36/36 | 24 | 3.333 | 4.872 | 2/9 |
| Add one wide-range high-input probe | 36/36 | 0 | 0.000 | 4.357 | none emitted; nine abstentions |

The fixed rising prior has MAE 5.111 in the compatible family under every design. The envelope is 9.111 units wide on average before the informative measurement. The omitted world shows why a set of curves fitting capped training values need not cover the actual peak: before the high-input probe, seven of nine held peaks fall outside the envelope. After the probe, nine abstentions are not nine accurate predictions or nine safe decisions. There are no wrong **decisive** envelope alerts in this fixture; cautious classification here does not mean the upper-range peak is covered. The clipped fit has omitted-world MAE 4.256/4.557/3.471 across the three designs and always emits a point. Retain both the costs of abstention and the comparator’s continued availability. The zero error for the correctly specified family follows from noiseless separation on an exact candidate grid. Do not claim a calibrated prediction interval, forecast or successful authentic transfer.

## Replay and next evidence

In a fresh directory containing these files, verify `sha256sum -c SHA256SUMS`. Run `python3 -I experiment.py > replay.json`, compare with `RESULTS.json`, then run `node verify.mjs`. The Python path uses exact rational fitting with integer quarter-unit outputs; the independent JavaScript path checks the expected candidate identities and rescored all 135 paired rows and six summaries. Two clean executions matched byte for byte. Inputs are deliberately selected scenarios, not 135 independent disasters.

Before applying this distinction to field data, obtain actual raw gauge range and status metadata, independent peak observations including high-flow cases, and separate physical censoring from observation saturation, rating limits and missingness. Test under noise and smooth/partially observed saturation before making an acquisition or flood-response recommendation. No prototype, frozen Track A, FY2025 outcomes, or sealed release changed.
