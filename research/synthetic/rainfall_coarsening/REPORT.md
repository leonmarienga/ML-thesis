# Finer rain timing narrows peak bounds but can amplify model error

**Synthetic; implemented, executed and independently recomputed. No field or funding model promoted.** Two completed rain hours supplied exact hourly totals. We enumerated 8,649 integer timing profiles in nine total-pair strata, matched across three possible data-generating mechanisms. A common one-store model inferred peaks using either uniform disaggregation, all timings consistent with the hourly totals, or only those also matching the first 20-minute depth of each hour. With no additional rainfall after that window, the maximum is a nowcast reconstruction, not a weather forecast. The dry tail is accounted for in the simulation. See the [locked protocol](PROTOCOL.md) for the fixture, loss and release fractions, and fixed alert threshold.

| Generating mechanism | Hourly: peak inside bounds | Finer: peak inside bounds | Hourly: wrong alerts / missed alerts / abstentions | Finer: wrong alerts / missed alerts / abstentions |
| --- | ---: | ---: | ---: | ---: |
| Nominal | 8,649/8,649 | 8,649/8,649 | 0 / 0 / 8,269 | 0 / 0 / 4,656 |
| Slower release | 3,656/8,649 | 260/8,649 | 0 / 0 / 8,269 | 2,465 / 0 / 4,656 |
| Higher infiltration loss | 6,397/8,649 | 2,570/8,649 | 0 / 0 / 8,269 | 1,118 / 0 / 4,656 |

The structural bounds narrowed in every profile. Average width fell from 3.206 to 1.144 depth units per step, or from 2.537 to 0.948 when each total pair received equal weight. Nominal threshold calls increased from 380 to 3,993 with no wrong calls (by construction, because the true timing and correct mechanism are inside the model family). Uniform disaggregation missed all 5,324 nominal threshold events, despite nominal mean absolute peak error of 1.060 depth units per step. It also missed every event in each shift world. In the slower case finer bounds gave 2,465 false alarms out of 2,615 alerts. In the higher-loss case finer bounds gave 1,118 false alarms out of 2,615 alerts. Abstentions are not counted as negatives. Equal total-pair weighting retains the same directional coverage finding: slower 40.2%→2.9%; higher loss 66.0%→25.2%.

The exhaustively enumerated profiles have no measured frequency and the bounds are not probabilistic prediction intervals. Sub-bin depths are perfect and integral by design; fixed loss per bin and constant routing are toy mechanisms. This isolates an observation-versus-model tradeoff distinct from comparing SWMM pulse order alone: more precise rainfall timing can make the wrong runoff model more confidently wrong. For physical testing, lock the peak target and timing bins, compare coverage and error separately, and admit only authenticated storm-level rain and outlet clocks before evaluating outside this synthetic fixture. No redesign or selection using the held shifts.

## Replay

Python 3.12.16, standard library, no network or seed. Two primary runs produced identical ledgers. The separate convolution verifier checks every input profile, all bound endpoints, and all three peak targets, without importing the stateful simulator; the simulator asserts exact mass balance. Reproduce from an isolated directory:

```sh
sha256sum -c SHA256SUMS
python -I -B study.py
python -I -B verify.py > replay.json
cmp replay.json summary.json
gzip -dc ledger.csv.gz > reference.csv
cmp ledger.csv reference.csv
```

No actual hydrology or monetary data were opened; frozen Track A and the FY2025 embargo are unaffected.
