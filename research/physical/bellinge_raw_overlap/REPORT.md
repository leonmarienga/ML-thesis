# RQ2: Bellinge raw level data passed integrity checks; rain event intensity is not a verified live lag

**Result.** One complete System2000 G71F05R Level Inlet member and the separate rain archive were verified. The archived support is enough for a limited retrospective comparison in principle, but neither rainfall first receipt nor a causal fine-resolution rain product is established. **No model was scored or promoted.**

## Exact recoverable source

The [previous source gate](https://github.com/leonmarienga/ML-thesis/blob/f87946917a8248e95b2766f96fd9103d634c2b79/research/physical/bellinge_causal_source_gate/REPORT.md) picked the inlet and gauge 5425. The official [sensor ZIP v2 file](https://ndownloader.figshare.com/files/30592560) supplied only the ZIP member header plus compressed stream, bytes **49801737–78453092 inclusive**. A timeout left 27,492,352 bytes; the exact remaining official range 77,294,089–78,453,092 was separately verified and appended. The combined **28,651,356 bytes** inflate to **398,213,202 bytes / 5,381,259 records**, with exact deflate EOF and central-directory CRC32 **8ede91c2**. This is member-level integrity, not a verified hash of the full 773 MB container. No source series or timeseries coverage mask was published.

## Matched archived support, not scored outcomes

Use the [locked protocol](PROTOCOL.md), independently in the May–August UTC windows. G71F05R level records are logged by PLC arrival; ceil each seconds-bearing record to its next minute, retaining only a slot's presence, not an arbitrary row as a model input. Rain is the exact [5425 event-intensity series](https://doi.org/10.11583/DTU.12509774.v2), no dry zero-fill, excluding all reported missing/rejected/heating/closure spans conservatively. Raw level measurements are only screened for the documented range and these calendar windows, not independently calibrated. All selected raw BASE counts were 4096 and STATE counts were zero; those codes do not certify reliable values or prove historical receipt to any intended user. The extra validity diagnostic found 1,440 exact timestamp/value repeats in the 2019 window, all on two consecutive UTC dates, and none in the other two windows.

| Year | Level slots with candidate depth (of 177,120) | Numeric rain labels retained after sidecars | Level t and t+10 plus complete 30-minute rainfall labels: nominal / +1 minute |
|---|---:|---:|---:|
| 2016 | 174,731 | 5,882 | 4,082 / 4,082 |
| 2017 | 176,367 | 7,241 | 5,359 / 5,359 |
| 2019 | 165,238 | 6,857 | 4,500 / 4,500 |

These are support counts, not equally spaced storms, independent samples, or evidence of equivalent candidate rosters. Moving the rain label by one minute changes the instantaneous same-slot join by +1, 0 and −1 respectively, despite unchanged full-history counts. A release clock must be proved independently; this sensitivity is not an assumed operational latency.

## A timing reason not to train on this rainfall as if it were observed minute-by-minute

[Appendix 2 of DMI Technical Report 03-04](https://www.dmi.dk/fileadmin/user_upload/Rapporter/TR/2003/tr03-04.pdf#page=37) documents an event-intensity encoding that spreads one 0.2 mm tip backwards to the previous tip. A later tip can therefore determine earlier-minute intensities; even withholding the last one minute does not in general remove look-ahead. DMI's [current portal](https://svk-prod.dmi.dk/svk-nedboersdata) labels these KM2/CSV exports as event intensities, not raw tip arrival logs. The precise transformation version and original tip/receipt stream for the DTU copy are not verified. Missing event-series timestamps are not reliable zeros without a separate reporting/coverage rule. Keep this event series for retrospective hydrology, not as a primary causal lag in the planned forward comparison.

**Next:** require immutable tip/receipt evidence or evaluate a separately specified coarser trailing-accumulation proxy. As a candidate, DTU rain v2 documentation names the DMI Årslev 06126 ten-minute preceding-interval totals. Verify exact interval end, value and missing-report conventions, gauge epoch, clock and spatial support before any matched level-only versus rain-added test. A coarser proxy must be labeled as such, not relabeled local rain or treated as delivered by its interval end. A published 2019 test using the archive already exists; no external-validation or observed inundation claim follows here. No changes to funding models, frozen Track A, the FY2025 embargo or the sealed review release.

## Replay

Retrieve the documented range with HTTP 206 and exact Content-Range, save as `range.raw` in private inputs; the SHA-256 is in [RESULTS.json](RESULTS.json). Also obtain the exact [noncommercial rain archive](https://ndownloader.figshare.com/files/30592644) named `#3a_Raingauges.zip` there. Use `python -I -B audit.py /path/to/private_inputs /tmp/support-masks.private.json | cmp RESULTS.json -`, and independently check the preserved aggregate against the private support masks with `node verify.mjs RESULTS.json /tmp/support-masks.private.json`. The second implementation uses prefix sums rather than counting runs. Full replay matched and a modified stream was rejected. Do not redistribute masks or rain records.
