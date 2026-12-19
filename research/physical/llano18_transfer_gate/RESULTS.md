# Llano River: fixed archive transfer test

**Outcome:** the locked panel passed at 367/384 decision slots. The prespecified square-root scaling reduced MAE versus both local controls at the 3-hour lead with 1-hour imposed delay. This is a one-episode retrospective case result, not grounds for model promotion.

## Source and station checks

- [USGS Mason site](https://waterdata.usgs.gov/monitoring-location/USGS-08150700/) and [USGS Llano site](https://waterdata.usgs.gov/monitoring-location/USGS-08151500/) match the archive station numbers and mapped coordinates. [USGS Mason station history](https://pubs.usgs.gov/wdr/WDR-TX-02/WRD-TX-02-4/pdf/VOL4-2002.pdf#page=200) documents a small 1971 relocation, not a relocation during the test. The [USGS Llano Water-Year Summary](https://downloads.regulations.gov/FWS-R2-ES-2019-0061-0002/attachment_31.pdf#page=94) describes the downstream location at the close of September 2018. The [InFRM assessment](https://webapps.usgs.gov/infrm/home/static/docs/whav-lower-colorado.pdf) crosswalk and [event-specific primary study](https://doi.org/10.1029/2025WR043053) corroborate the event-era same-mainstem station identities. No contradictory reach mapping was found. These checks support use of the archived discharge series, not invariance of flood ratings, sensor hardware or modern vertical datums throughout the event.
- The frozen areas were 3,247 and 4,197 mi²; no stage conversion or alternate contributing area. The case was intentionally selected after public event summaries; others have analyzed the same gauges during this flood. It is a distinct watershed from Washita and Big Dry Creek, not a blind population holdout.
- USGS JSON pagination: 1,000 + 303 Mason; 1,000 + 333 Llano; both tails show no next link, ending 2018-10-19 11:00 UTC. The CSV alternate link on JSON page 2 points back to page 1; the saved tails instead keep the returned next cursor and select CSV. Counts and UTC first/last keys match each corresponding JSON page. [Page metadata](pages.json) plus the locked URLs specify the four byte-preserved CSV downloads. Per-page SHA-256 and archive row-modification stamps are in [result.json](result.json); neither those stamps nor approval establishes original receipt.
- Code 00060, instant statistic 00011, cfs, one series per station, unique timestamps. Off-grid values (863 Mason, 888 Llano) were preserved but not used. Five Mason quarter-hours were absent; no Llano quarter-hour was missing. No in-grid rows failed the value or approval gate. Common per-day support was 96, 96, 87, 88; longest missing decision run 0.25 hours. There was no interpolation, trimming or retuning.

## Prespecified comparison

MAE in cfs, same 367 decision slots:

| 3 h lead / 1 h imposed delay | MAE |
|---|---:|
| Downstream persistence | 23,067.03 |
| Downstream local trend | 23,198.42 |
| Unit-scaled upstream increment | 17,698.84 |
| **Square-root area-scaled increment (primary)** | **17,873.06** |
| Area-ratio-scaled increment | 18,390.61 |

Primary signed differences: **−5,193.97 cfs versus persistence** (22.52%) and **−5,325.36 cfs versus local trend** (22.95%). Both signs persist across each descriptive single-day omission, but those omissions are not independent episodes. Unit scaling did slightly better in this setting; no post-hoc replacement. At six-hour leads the square-root arm lost to persistence at all three delays. At one hour with zero delay it lost to local trend. No uniform transfer gain or evidence of operational timing, flood warnings, funding, needs or aid delivery.

## Reproduce

Use standard-library Python. Unpack with `for f in *.csv.gz; do gzip -dc "$f" > "${f%.gz}"; done`, then `python replay.py > rerun.json && cmp rerun.json result.json && python verify.py`. The latter reads the exact compressed pages using independent SQL joins, checks support and reproduces 315 numeric metrics (MAE, RMSE, bias and day-omission MAE). Site/episode-specific archive case, not a trained model. No other episode data or FY2025 funding outcomes used.
