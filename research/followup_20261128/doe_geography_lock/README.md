# Freeze primary DOE geography before reading numbers

Use exactly the first-landfall jurisdiction for each of the 39 history-based cutoffs. This is a narrow coverage question chosen independently of outage values: a report may have no eligible state or territorial row, especially for remote early anchors. If the report has no separately identified geography of that exact scope, mark missing. A multi-state total, another landfall's state, or utility-only data without the requested jurisdiction is not a substitute. Do not condition the candidate list on any outage magnitude, restoration percentage, FEMA obligation or report selected by eventual peak. Treat jurisdiction as a reporting unit, not as universal exposure.

The [immutable inputs](https://github.com/leonmarienga/ML-thesis/tree/6ffc132d79cd616ef7b14952499372ad75c73a92/research/followup_20261128/doe_landfall_cutoffs/results) supply the event and time clocks. The [geography ledger](geography-lock.csv) derives the primary only and preserves the archive/supplemental cohorts and unevaluated report match. The same inputs produced two byte-identical builds. The historical landfall definition remains unchanged. No DOE bulletin, numeric outages, FEMA data, reserved FY2025 outcomes or model was accessed here.

## Dorian boundary illustration, not a broadened primary

The [official archived public advisory](https://prod-west-nhc.woc.noaa.gov/archive/2019/al05/al052019.public.017.shtml) printed August 28, 2019 at 15:00 UTC, 30 minutes before the frozen St. Croix origin. It identifies hurricane warnings for the U.S. Virgin Islands and for Vieques and Culebra (part of Puerto Rico), and lists Puerto Rico under a hurricane watch and tropical storm warning. None of the British Virgin Islands, later U.S. mainland landfall geography, or Puerto Rico is the frozen primary for Dorian. A warning anywhere in a jurisdiction would only support optional inclusion, not a claim that the whole jurisdiction was exposed. Puerto Rico warning types and sub-jurisdiction extent would have to remain distinct in any secondary map.

The [NOAA advisory list](https://prod-west-nhc.woc.noaa.gov/archive/2019/DORIAN.shtml) and adjacent intermediate public advisories bound that nominal choice: 16A was printed 12:00 UTC with a correction label and 17A was printed 18:00 UTC, after the anchor. The corresponding [forecast/advisory 17](https://prod-west-nhc.woc.noaa.gov/archive/2019/al05/al052019.fstadv.017.shtml) was explicitly corrected while retaining 15:00 UTC. The public text 17 did not show that label. Neither a nominal time nor the absence of a label proves archival bytes were the exact public vintage at the cutoff. Keep product families, versions and independent first-public evidence separate. The [DOE Dorian index](https://www.energy.gov/ceser/hurricane-dorian-situation-reports) does not assign the exact release and observation clocks to all editions at those early territorial cutoffs.

Do not expand this example into an evaluation until the broader advisory selector, jurisdiction mapping, corrected-vintage controls and missingness policy are fixed separately for all eligible events. This illustration is source feasibility, not DOE first-posting or outcome validation.

```bash
python -I -S lock.py landfall-anchors.csv research-cutoffs.csv fresh-geography-lock.csv
python -B verify_dorian.py /path/to/captured-nhc-html
```
