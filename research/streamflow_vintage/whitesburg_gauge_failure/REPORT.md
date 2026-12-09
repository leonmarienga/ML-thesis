# Whitesburg, July 2022: a failed gauge is not a negative flood label

**RQ2 authentic physical evidence | documentary audit | 2026-12-09.**
This is a new check of observation loss on the July 2022 Kentucky episode, which had already been examined in the model's Kentucky coverage pilot. It is not an independent performance cohort. It complements, rather than reruns, the Whitesburg NWM archive and reach metadata check. No funding or reserved FY2025 outcomes were accessed.

## Question and source ledger

Does a missing live gauge value imply a low peak, and do contemporary and retrospective stage claims have the same evidentiary use? The six narrowly transcribed records in [evidence.tsv](evidence.tsv) distinguish gauge status reports, a retrospective stage report, and impact-onset proxies. Sources were checked against their publisher pages, not used as complete machine-readable event feeds.

- [USGS first project alert](https://water.usgs.gov/alerts/item_2022-07-28_10:29:24.html), dated **14:29:24 UTC July 28**, described intermittent transmission as the gauge approached inundation and an earlier exceedance of its record. No exact sample value, original public release clock or user receipt is supplied.
- [USGS second project alert](https://water.usgs.gov/alerts/item_2022-07-29_09:35:12.html), dated **13:35:12 UTC July 29**, described the gauge as destroyed and reported an exceedance of at least 6 ft above the historical crest before destruction. The two alert timestamps are 23 h 05 min 48 s apart. This is not the time between first and last packets or the duration of the outage.
- The [NWS event review](https://www.weather.gov/jkl/July2022Flooding) gives the previous record as 14.7 ft and describes a pre-failure reading near 21 ft. The [Kentucky Geological Survey annual report, PDF page 2](https://kgs.uky.edu/kgsweb/olops/pub/kgs/s_13/KGS13AR82023.pdf#page=2) separately attributes a rounded 22.0 ft at 11 a.m. July 28 (15:00 UTC under EDT) to the records it cites. These reports do not establish whether their stage values are the same observation edition or how the later value was acquired. The latter is not substituted as a live packet or an exact independent crest. No peak discharge or recurrence estimate is inferred.
- The NWS review also describes two distinct photo reports whose onset was **assigned** from the same gauge thresholds (06:20 and 06:30 EDT). The imagery may support flooding at those places, but the assigned times cannot independently validate the gauge's threshold timings. An onset stamp is not an issue/receipt stamp.

## Executed clock and threshold checks

The three illustrative cutoffs were chosen to cover two assigned photo times, then the first status document, then the second. They are not actual relief decision dates. Applying a comparator to *any* cited clock, even if not an availability clock, would select **2/3/5** rows. Restricting the comparator to alert document timestamps gives **0/1/2**. Requiring verified recipient clocks gives **0/0/0**. The first two spurious selections arise from the gauge-derived impact clocks; the last cutoff adds a retrospective stage with an earlier claimed observation time. The release/receipt columns are genuinely unknown, not populated with edition dates.

As a **documentary, retrospective** sensitivity check, pairing the 14.7-ft reported prior crest with the second alert's at-least-6-ft increase implies a conditional reported lower bound of 20.7 ft if they refer to the same crest reference and datum. It supplies no upper bound. At the illustrative (not official) 21.5-ft threshold, the pre-destruction statement cannot resolve either side; the later KGS rounded central value sits above it. Coding this uncertain label as “below” because the lower bound is below 21.5 ft would force a negative with no evidentiary basis. An unresolved label is not a prediction error, nor should it be silently dropped from a coverage denominator.

| Use | Disposition |
|---|---|
| Retrospective case documenting severity-linked telemetry loss | Supported by the two USGS descriptions, not a population missingness rate |
| Independent validation of impact timing against the named gauge crossings | Rejected; both onset times reuse the crossings |
| Exact as-of quantitative input or independent observed peak label | Not admitted; packet/edition provenance, datum alignment and receipt evidence remain unresolved |
| NWM skill, funding, humanitarian need, or route-passability evidence | Not tested or inferred |

## Replay and next gate

Run `python -B replay.py | cmp - results.json` and `node verify.cjs` from this directory. The Python result was byte-identical on two executions; JavaScript independently verified UTC elapsed time, hand-enumerated admissions, documentary lower-bound arithmetic and the threshold distinction. This replays the checked documentary transcription; it does not re-fetch or authenticate live telemetry. Raw source bytes were not preserved in this audit. Keep the active gauge-outage flag and retrospective observations as separate fields; seek versioned delivery receipts and a documented crest method before using the event as a quantitative as-of benchmark. Do not treat nearby gauges or the approximate onset photos as interchangeable substitutes.
