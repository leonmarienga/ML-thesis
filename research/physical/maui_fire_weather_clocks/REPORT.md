# Maui fire weather: the warning existed before the event, the new local sensors did not (RQ2)

**Result:** The retrieved NWS products document a pre-event **regional forecast warning** for the 2023 Maui Leeward West fire zone. They do not document a local wind measurement or tell us when a particular recipient received the warning. The later station deployments cannot supply August observations. No numeric local response-time feature was admitted.

## Historical product epoch and version replay

Selected the August 5–10, 2023 **UTC** PHFO daily archive listings and retrieved all 12 listed RFWHFO editions on those six listing dates (none listed on the 5th; archive completeness beyond these listings is unverified). The [NWS zone-change notice 23-118](https://www.weather.gov/media/notification/pdf_2023_24/scn23-118_hfo_fire_zone_changes_032024.pdf), tables 1 and 2, lists **HIZ218** as Maui Leeward West before the scheduled March 2024 fire-zone change and HIZ328 afterward. Do not use HIZ328 or the similarly named public forecast zone HIZ018 to join August 2023 fire products. No current polygon was substituted for the historical zone.

| Selected version or boundary | UTC | HST | Interpretation for HIZ218 |
|---|---|---|---|
| [NEW fire weather watch](https://mesonet.agron.iastate.edu/api/1/nwstext/202308061333-PHFO-WWHW80-RFWHFO) | Aug 6 13:33 | Aug 6 03:33 | FW.A event 0001; forecast interval begins the next day |
| [UPG watch and NEW Red Flag Warning](https://mesonet.agron.iastate.edu/api/1/nwstext/202308071315-PHFO-WWHW80-RFWHFO) | Aug 7 13:15 | Aug 7 03:15 | FW.W event 0001, separate significance from FW.A |
| Announced warning starts | Aug 7 16:00 | Aug 7 06:00 | 165 minutes after issue |
| [First retrieved extension](https://mesonet.agron.iastate.edu/api/1/nwstext/202308090139-PHFO-WWHW80-RFWHFO) | Aug 9 01:39 | Aug 8 15:39 | End shifts from Aug 9 16:00 UTC to Aug 10 04:00 UTC |
| [Second extension](https://mesonet.agron.iastate.edu/api/1/nwstext/202308100104-PHFO-WWHW80-RFWHFO) | Aug 10 01:04 | Aug 9 15:04 | End shifts to Aug 10 16:00 UTC |
| [Cancellation](https://mesonet.agron.iastate.edu/api/1/nwstext/202308100649-PHFO-WWHW80-RFWHFO-AAA) | Aug 10 06:49 | Aug 9 20:49 | Explicit CAN 551 minutes before the prior scheduled end |

- A label based on the generic RFWHFO product identifier would treat watch and warning as the same thing. A join on validity alone can retrofit an extension or miss an explicit cancellation. The first extension and second extension were each issued before the then-scheduled end. The all-zero start on continuations/extensions/cancellation inherits the verified start of the warning event; it does not reset the clock. UGC header purge time is not the VTEC validity endpoint. Big Island HIZ227 is a separate segment in the original warning and is not substituted for HIZ218.
- At the **14:55 HST August 8** start of the assessment period documented by the [Hawaiʻi Attorney General](https://ag.hawaii.gov/maui-wildfire-investigation-resources-page/), the selected state is warning in window. Nominal lead from the initial warning issue to that reference is 35 h 40 m. This is not warning-to-receipt or time from issue to actual ignition; it uses the assessment reference as stated. In this case the watch and warning were not first issued on the same local day. The [County after-action report](https://www.mauicounty.gov/2023-Wildfire-After-Action-Report#page=66) gives August 5 in its discussion of NWS alerts. Preserve its account of earlier alerts, but do not assign its date to the exact August 7 FW.W NEW record.
- The issue headers and the encoded clock agree; the archive does not provide first-public distribution timestamp or a recipient log for each edition. The warning is therefore an **issue-time reconstruction / retrospective forecast candidate**, not a verified decision-time input. No assertion about delivery or forecast skill follows from this chronology.

## Measurement and deployment gate

| Evidence | Supported use | Excluded inference |
|---|---|---|
| [FSRI Phase Two revised report](https://d1gi3fvbl0xj2a.cloudfront.net/2024-10/FSRI_Lahaina_Report__Redactions_10022024_Rev1%20(1).pdf#page=50), section 3.2.1.1 | Retrospective evidence that no RAWS were in West Maui at the time of the fire, and that the Honolulu airport ASOS (PHNL) was used for the warning criteria | PHNL as a Lahaina wind observation, or absence of every other type of sensor |
| [DLNR September 19, 2023 notice](https://governor.hawaii.gov/newsroom/dlnr-news-release-use-of-remote-weather-stations-are-helpful-when-monitoring-fire-conditions-sept-19-2023/) | Reported portable roster of two sites in Lahaina and one above Mā‘alaea. Photos are labeled September 11; the equipment pool was one state unit and two ordered from the NIFC depot | Exact activation or first-record time, station IDs, allocation of ownership to each site, or backfilling August observations |
| [Forest Service FS-04 base form](https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-FS-04.pdf) | September 7 obligation entry and approved weather-station support scope | Proof that FS-04 purchased a particular unit or that the approval/obligation date is a measurement date |
| [NWS HADS current Hawaiʻi metadata](https://hads.ncep.noaa.gov/cgi-bin/hads/interactiveDisplays/getMetaListByState.pl?sortedby=2&state=HI) | KPDH1 is listed for the Keālia Pond NWR RAWS and can guide a separate off-site data search | Matching to one of the unnamed portables, confirmed site/sensor epoch and observations in August 2023, or treating Keālia as a Lahaina sensor |

Thus this episode can support **forecast provenance** and **retrospective coverage-gap validation**. It does not support a numerical validation of August West Maui winds from the September instruments or a model promotion. A historical local measurement would still require station and sensor IDs, coordinates and installation epoch, measurement interval and height, quality flags, and independent availability evidence. Off-site data would require a separate representativeness test and cannot validate a local signal merely because they are on the same island. This remains one 2023 episode; no funding labels, other declarations, participant data or FY2025 outcomes were read.

## Reproduce

[RESULTS.json](RESULTS.json) has all exact archive paths, issue times and HIZ218 commands; use the 12 matching files in BULLETIN_SHA256SUMS. DISCOVERY_SHA256SUMS fingerprints the six listing pages and the publisher-hosted report; those pages are not score inputs. The listing URLs use `https://mesonet.agron.iastate.edu/wx/afos/list.phtml?day=DD&month=08&source=PHFO&year=2023` for `DD=05..10`. A changing listing's full HTML may differ; the archived bulletin bytes are the replay pins. The Python extractor resolves the issue and validity timeline. The separate JavaScript check uses fixed states and independent time arithmetic across 20 cutoffs.

```sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py /path/to/bulletins | cmp RESULTS.json -
node verify.mjs | cmp VERIFICATION.txt -
```
