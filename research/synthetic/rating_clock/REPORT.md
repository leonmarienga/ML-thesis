# RQ2: when a dynamic correction borrows a future sample

This fictional experiment tests a clock and noise sensitivity, not the USGS dynamic-rating solver. It is motivated by the distinction between [reconstructing flow from an observed stage series and forecasting](../../followup_20261128/dynpound_intake/REPORT.md). We ask when a fixed derivative-based correction outperforms a purely local stage proxy, and how that result changes when the derivative uses future samples.

Under the [locked protocol](PROTOCOL.md), the stage is a compact quartic pulse on a positive baseline, scored on the same samples for all methods. The synthetic target is stage plus either zero or one-half its analytic derivative. We crossed both mechanisms with two pulse widths, two sampling steps and two alternating noise amplitudes. The static rule uses the current measured stage; the backward rule adds half of a one-step backward derivative; the centered rule adds half of a centered derivative. Backward is same-time eligible only if current and previous samples have actually arrived. Centered uses t+dt and is never a same-time predictor. None is a forecast of an unknown future stage. No training, parameter search, authentic records or clipping.

| Synthetic mechanism | Backward better than static | Centered better than static |
| --- | ---: | ---: |
| No true derivative correction | 0/8 | 0/8 |
| True half-derivative correction | 6/8 | 8/8 |

In both failed backward conditions under the matching mechanism, the longer pulse has alternating noise amplitude 1/2. At unit sampling step, MAE is 0.724 for the static rule, 0.997 for backward, and 0.500 for centered (rounded from the exact ledger). The centered difference cancels this invented error pattern between its two neighbor samples; the backward difference can amplify it. This illustrates a mechanism by which a retrospective method can look stronger than a time-valid alternative, not a general claim that centered derivatives win or that real telemetry has this noise. A derivative effect absent from the target made both adjustments worse in all eight constructed cases.

A future comparison should log observation availability, report a strictly backward baseline, and assess changing cadence, measurement quality and true out-of-sample episodes before promoting a correction. The results are in abstract units, are not Saint-Venant physics or a real rating relation and cannot validate the Midland forecast or calibrate disaster-funding predictions. No FY2025 outcomes, Track A changes, field data, participant evidence or package replacement.

Run `python -I run.py | cmp RESULTS.csv` and `python -I verify.py`. The verifier expands the quartic, uses an independent equivalent derivative formula and reconstructs the predictions with local stencil dot products. Exact fractions matched for all 16 scenarios. An initial verifier assertion guessed improvement counts incorrectly while the row-level checks passed; the speculative assertion was replaced with a design-count check and the exact data were unchanged.
