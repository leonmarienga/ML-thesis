# Big Dry Creek: fail-closed cross-watershed test

**The locked coverage gate failed; no model was scored.** The exact historical extract was complete as returned by the API, but the downstream archive omitted 26 of 1,021 expected quarter-hours. These omissions affect the anchor, lookback and verification timestamps; only 754/960 decision slots are available in the common nine-setting panel, below 864. Three local days fell below 72 slots (19, 38 and 68). The longest gap was 10.25 hours, above six. Individual settings had 886–897 eligible slots; using distinct rosters would hide the failure of the prespecified comparable panel.

Before acquiring the scoped extracts, we matched both exact 2013 stations to sites 31/32 in the [USGS incident report table](https://pubs.usgs.gov/sir/2015/5119/sir20155119.pdf#page=37). The [watershed association](https://www.bigdrycreek.org/about-5) places the Fort Lupton USGS gauge downstream, on the same main stem; its [2021 report](https://static1.squarespace.com/static/5e56e4bb1fb797198395d9a5/t/62c8ab1b69660d4a47fd9787/1657318174533/2022_%2BBDC%2BAnnual%2BReport_2021.pdf#page=58) identifies a separate state gauge moved after the flood and shows the intervening diversions. We did not treat the state relocation as the USGS site's history or substitute a different site. The two 2013 archived series each have one ID, one location and the same USGS instantaneous discharge parameter; no equivalence to a current rating curve or historical receipt is inferred.

The [locked URLs](spec.json) returned 1,021 and 995 rows in the service's JSON view with no next link, and their public CSV alternates matched those counts. Both are archived losslessly; `result.json` carries original file hashes and source timestamps. All returned rows were approved, unqualified, unique and in scope. Missing slots are not measured zeros, and their cause is not established. The independent SQLite timestamp join matches the coverage analysis; no values were reconstructed or predictions generated.

```sh
gzip -dc up.csv.gz > up.csv
gzip -dc down.csv.gz > down.csv
python3 replay.py > result_reproduced.json
cmp result.json result_reproduced.json
python3 verify.py
```

This result is an honest negative on archive eligibility, not a negative skill score. Neither Washita improvement nor a cross-watershed efficacy claim is confirmed. No FY2025 outcomes or FEMA targets accessed.
