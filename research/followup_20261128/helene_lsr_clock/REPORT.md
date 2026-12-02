# Helene-period preliminary local storm report: occurrence versus issue

This is a one-report **clock-admission witness** from an already studied storm period, not an independent validation event or an operational route label. The acquisition was fixed to IEM product identifier `202409271327-KGSP-NWUS52-LSRGSP` from the historical issuing-office index. No later correction search, structured event export, funding join or model scoring was performed.

| Clock | Exact reading | Interpretation |
| --- | --- | --- |
| Reported occurrence in body | 09:23 EDT, 2024-09-27 = 13:23 UTC | Event time given in one preliminary entry; not a measured crossing time or first public record. |
| NWS product issuance | WMO `271327` agrees with 09:27 EDT, 2024-09-27 = 13:27 UTC | Earliest issue-based eligibility of this version; not receipt. No correction designator in this copy; that does not rule out other editions. |
| IEM archival index | `LSRGSP @13:27`, identifier embeds the same UTC minute | Matching archive reference; not an independent 2024 receipt timestamp. |
| Archive retrieval (this study) | 2026-12-02 17:18:02 and 17:18:39 UTC, HTTP 200 on documented raw route | Two byte-identical bodies, cache miss then hit. These are current HTTP dates from the same archive, not historical dissemination. |

At 13:25 UTC on that date, selecting by occurrence alone would admit this report two minutes before the bulletin was issued. At 13:30 it clears only the issue-time rule; a recipient-availability rule still marks it unknown. Those are illustrative cutoffs around the two observed clocks, not verified agency or dispatch decision times.

The body classifies the event as flash flood, gives a location six miles east of Huntersville (35.41° N, 80.73° W), Cabarrus County, North Carolina, credits emergency management, and reports a road closing at Poplar Tent Road and Cox Mill Road because water was flowing over a bridge. This is not a surveyed bridge or water depth, exact physical failure interval, reopening record, vehicle-class access finding, or measure of actual relief deliveries. A single preliminary spot report cannot establish coverage, certify passability of unreported roads, or measure detection latency in other storms.

## Provenance and replay

- [IEM issuing-office date index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?day=27&month=09&source=KGSP&year=2024) fetched HTTP 200 on 2026-12-02 at 17:17:33 UTC. Full HTML was 124,502 bytes, SHA-256 `ac87c257cbd69833f1df0025f04eb7eb51e72083e21866743cb1e689cc5e32cf`; only the anchored matching index fragment is stored with the study.
- The index's [viewer link](https://mesonet.agron.iastate.edu/p.php?pid=202409271327-KGSP-NWUS52-LSRGSP) returned upstream HTTP 503 on one attempt. The [documented IEM raw product route](https://mesonet.agron.iastate.edu/nws/text.php) served the [exact identifier](https://mesonet.agron.iastate.edu/api/1/nwstext/202409271327-KGSP-NWUS52-LSRGSP). Raw API body `native.txt`, 558 bytes, no line-ending or whitespace changes, SHA-256 `8750232a292badd3c05d27d33a2d2dd7e138c4963c720a2731efaba6bcaa0cde`. It is the IEM API representation, not a wire capture from NOAA.
- The [NWS product specification's preliminary report examples](https://www.weather.gov/media/directives/010_pdfs/pd01005017curr.pdf#page=44) independently document separate fields for issuance and occurrence. IEM distinguishes the identifier clock from the [structured export's event filtering](https://mesonet.agron.iastate.edu/request/gis/lsrs.phtml). The structured product was not used as evidence of release.
- `python -I verify.py` verifies the digest, both clocks, exact index anchor and three cutoff decisions. Four mutations (correction suffix, wrong timezone, future occurrence time, wrong occurrence day) must fail the witness-specific parser. It is intentionally not a general LSR parser. No case was joined to FEMA obligations; frozen Track A and FY2025 were not accessed or modified.
