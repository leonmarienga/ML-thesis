# Vermont flood marks: event, site and severity-measure support

## Provenance and scope

The [USGS scientific investigations report 2025–5016, v1.1](https://pubs.usgs.gov/publication/sir20255016/full) describes the July 2023 flood, including comparisons with Tropical Storm Irene in 2011. Table 1 identifies six peak streamflows estimated with indirect methods. Its high-water-mark comparison section reports 103 matched sites on 17 rivers and a separate 45-streamgage peak-flow comparison. The [USGS catalog record](https://catalog.data.gov/dataset/high-water-mark-data-from-the-july-2023-flood-in-vermont) describes 547 marks on 31 rivers and a separate matched table based on shared hydraulic settings. That is not 547 independent event outcomes. The [release DOI](https://doi.org/10.5066/P14XBBAT) resolves to ScienceBase, which returned HTTP 403 in the research browser. Neither original CSV was obtained. The [University of Vermont HydroShare candidate](https://hydroshare.cuahsi.org/resource/5d88721054a5458d93ad837192f38abb/) for July and December 2023 did not load (transport error); abstract-level discovery only, no raw bytes or cross-provider match.

## Documentary calculations

- USGS reports 71 surveyed sites higher during Irene versus 32 higher in July 2023. The report describes a mixture of directions along seven of the 17 rivers. Keep that location support; do not assign one event ordering uniformly to every reach. The separate peak-flow comparison is 25 versus 20 gages and cannot be joined to the mark counts without site keys and spatial support.
- At the site upstream of the Mad River near Moretown reference gage 04288000, the report gives Irene peak water surface 591.78 ft and Irene minus July 2023 of 18.66 ft. Subtraction gives 573.12 ft as an implied July value from the rounded prose. This is not a new observation or the streamgage's local stage.
- Among the six prespecified Table 1 sites, ranking by observed-event estimated discharge versus discharge per drainage area changes nine of 15 pair orders. The Waterbury Winooski reach (04288040) ranks first by absolute discharge and last by per-area discharge. Neither is a universal ranking of damage, exposure, need or severity; the normalization only compares two explicitly different physical summaries.
- For hypothetical classification at annual exceedance probability ≤1%, three of the six reported ranges clearly pass, one clearly does not, and two listed 1–2% are conservatively unresolved at the inclusive boundary. If the criterion is strictly <1%, three pass and three do not. An AEP band describes modeled recurrence at a site, not the probability that a specific local row will be flooded at decision time.

## Admission

Accept the report-level comparisons as retrospective documentary evidence, not timestamped predictions, device receipt, county coverage, funding labels or a separate holdout for the already examined Montpelier 2023 episode. No new model score or training. Next, if accessible, recover and hash the two source tables, then verify mark quality, feature vintage, site and vertical references before testing any independent December event. The report's 2025 publication year does not make its 2011/2023 observations FY2025 FEMA outcomes; no such outcomes were touched.

## Reproduce

From this directory run `python3 replay.py > reproduced.json && diff -u results.json reproduced.json && node verify.js`. The extract is a small numerical transcription of the published report (not a substitute for original raw files). Python ranks and classifies with rational arithmetic; Node independently cross-multiplies discharge/drainage area and verifies threshold classes and count arithmetic.
