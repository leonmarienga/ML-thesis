# Does a synthetic gust correction transfer across observation clocks?

**3 December 2026 · RQ2 synthetic method study.** Reconstruction of an invented whole-window peak after the event, not a forecast of a future peak. No historical measurements, labels or trained thesis model entered the experiment.

The [fixed protocol](PROTOCOL.md) uses a wide triangular envelope plus a short or broad localized burst. Two disjoint synthetic training pools, one broad-only and one mixed, use six-slot routine sampling. Correction is a training residual median, pooled or grouped by observed maximum and local observation gap. Binned arms also estimate an upper value by adding the within-cell 90th-percentile residual. Synthetic observations at test use a matching routine clock, extra threshold-triggered specials, or an 18-slot blackout after the first threshold crossing. Each group uses the same 300 underlying curves across all three clocks, so the comparisons isolate changed sampling on these curves. The peak itself is not a model input. Outage and report triggering are pedagogical, not provider policy.

| Held burst | Observation clock | Observed max MAE | Broad cell MAE | Mixed cell MAE | Broad / mixed upper-value coverage |
| --- | --- | ---: | ---: | ---: | ---: |
| Broad | Routine | 2.479 | 1.601 | 2.065 | 88.3% / 94.7% |
| Broad | Special | 0.144 | 1.884 | 2.886 | 100.0% / 100.0% |
| Broad | Blackout | 11.958 | 11.029 | 7.838 | 20.3% / 64.3% |
| Short | Routine | 7.812 | 7.224 | 5.201 | 34.7% / 73.7% |
| Short | Special | 0.666 | 2.303 | 2.737 | 92.0% / 100.0% |
| Short | Blackout | 13.048 | 12.182 | 8.208 | 11.7% / 57.7% |

MAE in fictional metres per second; coverage is descriptive over generated peaks. The [complete ledger](RESULT.json) also contains the pooled broad control and signed error. Broad binned calibration marginally beats broad pooling on matched broad routine traces but loses to the pooled broad correction on short routine traces. Under special sampling, extra reports can directly expose the burst; the positive corrections then increase error even when upper estimates cover nearly every sample. Broader pretraining improved blackout point estimates against the observed maximum but did not recover credible upper coverage or eliminate large underestimates. Failure in the blackout is not a statement about the frequency of real sensor outages. This supports qualifying or withholding a transfer claim when clock behavior is unknown, not a correction to apply to the Guam observations.

**Replay:** `python -I -S run.py > regenerated.json; cmp RESULT.json regenerated.json; python -I -S verify.py`. Exact integer calculations and fixed hash draws avoid random-environment variation. Two training pools have 400 each with disjoint keys, no measured donor data. The repeated held trace matches [its pinned SHA-256](TRACE_SHA256.txt). Independent SQL reperformed 7,200 scores over 600 held curves and checked 24 aggregate cells, paired latent truth, no duplicate trace keys, and monotonic sampled maxima from adding specials or removing observations. In synthetic-only data this tests mechanisms and failure modes; it does not establish field coverage, skill, mitigation value, casualty/damage effects or an operational wind model. Current manuscript package and Track A/FY2025 policies remain unchanged.
