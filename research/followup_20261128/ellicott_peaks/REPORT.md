# Ellicott City 2018: published reach peaks and an empty gauge-catalog query

**Three published indirect reach estimates; zero rows in the scoped Peaks API.** The two results refer to different sources. Neither provides discharge at the preliminary report's time.

The [locked scope](PROTOCOL.md) fixed the three sites and 27 May 2018 event first. [USGS Fact Sheet 2021–3025, Table 2](https://pubs.usgs.gov/fs/2021/3025/fs20213025.pdf#page=4) and its [older-named indexed copy](https://pubs.usgs.gov/fs/2021/3025/fs20213025_old.pdf#page=4) agree on the three site/name pairs and six area/discharge cells. The narrative confirms the methods. Direct PDF and publication page fetches returned HTTP 403; this is a publication-linked transcription checked across indexed views, not a byte-preserved PDF or two independent measurements. The [USGS publication record](https://pubs.usgs.gov/publication/fs20213025) dates the report to April 2021, DOI 10.3133/fs20213025.

| USGS site | Reach | Drainage area (mi²) | 2018 estimated peak (ft³/s) | Method |
| --- | --- | ---: | ---: | --- |
| 01589017 | Hudson Branch | 1.26 | 3,000 | Culvert flow plus road overflow |
| 01589019 | Tiber Branch | 0.53 | 2,700 | Slope-area |
| 01589021 | New Cut Branch | 1.53 | 6,160 | Slope-area |

USGS used surveyed high-water marks and geometry after the flood. It reports peak **stage** at the Howard County flood-warning gauge near the Hudson computation reach around 17:53 EDT (21:53 UTC), not an independently established time for the 3,000 ft³/s estimate. The individual Tiber and New Cut peak times are unknown. The peaks cannot be added as if synchronous or used as discharge at either 22:16 or 22:26 UTC. New Cut has the highest absolute peak, Tiber the highest simple peak/area ratio; the latter is descriptive, not a hydrologically scaled statistic or site risk ranking.

Under the separate [catalog scope](CATALOG_SCOPE.md), exact-site water year 2018 requests to [USGS v1 Peaks](https://api.waterdata.usgs.gov/ogcapi/v1/collections/peaks?f=html) returned HTTP 200 around 2026-12-02 20:10:14 UTC. All three exact JSON receipts return zero features. The queries do not reproduce the table, but neither disprove the measurements nor establish why the records were not served through that endpoint.

This physical comparator applies at reach/event scale. It does not authenticate receipt of the [preliminary report](../ellicott_lsr_clock/REPORT.md) or substantiate its specific building claims. No point/clock match, forecast or decision-time admission, dimensions of inundation, routing benefit, model result or funding join. No 2016 or reserved FY2025 outcome entered this ledger; Track A unchanged. Replay: `sha256sum -c SOURCE_SHA256.txt` and `python -I verify.py | cmp CHECK.txt`.
