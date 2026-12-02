# Ellicott City 2018: distinct-episode preliminary report clock check

**Result:** One preliminary Ellicott City report passed the issue-time gate, but none passed authenticated recipient availability. This is a different storm from the Helene witness, not an independent funding, forecast or allocation validation event.

The [locked plan](PROTOCOL.md) was recorded at 2026-12-02 19:11:09 UTC before inspecting source messages (SHA-256 `a78039a27d37ee208db5353ebc52e909d71ef14308a9aeff763639291d2c323c`). It set a 23:00 UTC illustrative cutoff and selection by office, product, UTC issue window and cap before the contents were known. The [IEM date index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?day=27&month=05&source=KLWX&year=2018) returned HTTP 200 (2026-12-02 19:11:30 UTC; 117,656 bytes; SHA-256 `1d2a9df65faee650e0c0dcbf86869d5e4ed488b7f3ca4bbddc896d050e408d47`). The ten matching index links are preserved as excerpts. Five IDs were strictly after 22:00 in the locked window; all five [documented raw API](https://mesonet.agron.iastate.edu/nws/text.php) reads returned HTTP 200, and exact response bytes and hashes are included. No earlier body was substituted and no other region, date or product was screened.

| Index UTC | Locality / disposition | Clock result |
| --- | --- | --- |
| 22:26 | Ellicott City, Howard County, MD; flash flood | Body occurrence 22:16 UTC; WMO, issued prose and index agree at 22:26. Clears issue gate, ten minutes after occurrence. |
| 22:47 | Eastport-area marine wind; excluded | Clocks align for issuance. |
| 23:00 | Elkridge, same county; excluded | Clocks align at cutoff, but wrong location. |
| 23:19 | McNeill area, WV; excluded | Index and prose 23:19, WMO 23:20. Keep genuine conflict, do not select a preferred timestamp. Wrong location also. |
| 23:22 | Baker, WV; excluded | Clocks align for issuance. |

The [22:26 raw report](https://mesonet.agron.iastate.edu/api/1/nwstext/201805272226-KLWX-NWUS51-LSRLWX) credits emergency management and includes reports of building collapses during significant flash flooding. That is a preliminary report, not verified collapse counts, route status, physical depth, exact inundation start, or measured severity. It was already later than the official [NWS retrospective chronology's](https://www.weather.gov/lwx/EllicottCityFlood2018) 16:40 EDT flash-flood emergency, so it cannot be labeled the first alert or the earliest available hazard information. At a purely illustrative cutoff between 22:16 and 22:26, occurrence-only filtering would incorrectly admit this later product. Even at 23:00, the archive identity and issue stamps do not certify original public or recipient receipt.

A separate [USGS field investigation](https://pubs.usgs.gov/publication/fs20213025) used post-event high-water marks to estimate peaks at Hudson Branch, Tiber Branch and New Cut Branch. This is a candidate independent **physical comparator source**, not a verified point-level match to the spot report, data available at the cutoff, evidence of specific building damage, or a receipt record. The pilot did not extract or score those peak observations. It also did not join FEMA outcomes, inspect the FY2025 reserve, or change frozen Track A. Future evaluations require explicit episode-disjoint sampling and appropriate measurements; report absence in this narrow intake is not absence of flooding.

Run `sha256sum --check SOURCE_SHA256.txt` and `python -I verify.py | cmp CLOCKS.csv`. The case-specific standard-library replay checks all five digests and reconstructs the clocks from EDT prose, event date and WMO group separately. It intentionally quarantines archive clock conflicts and does not claim to be a general LSR parser.
