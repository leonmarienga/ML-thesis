# Joplin 2011: a city match does not identify a warning's storm

**RQ2 intake decision:** retain warning 0031 and its timed updates as authentic, issue-timed warning evidence. Exclude warning 0030 from lead-time estimates for the target tornado. Do not treat either as verified individual receipt, as an observed damage footprint, or as a predictor of FEMA obligations. This is one selected episode, not independent model validation.

## Scoped archive replay

The [protocol](PROTOCOL.md), written before retrieval, fixed KSGF, the 22:00–23:00 UTC window, product families and a 22:30 UTC research cutoff. The [IEM date index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?day=22&month=05&source=KSGF&year=2011) yielded 12 exact IDs; all 12 [raw API](https://mesonet.agron.iastate.edu/nws/text.php) responses were recovered. For all 12, the WMO issue day/minute, statement's issued local time and archive ID agree. Seven products were issued by the illustrative cutoff, including two new tornado warnings naming at least part of Joplin. Archive clocks do not establish earliest broadcast second or receipt.

| UTC on May 22 | Product and warning identifier | Admission |
| --- | --- | --- |
| 22:09 | [New 0030](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222209-KSGF-WFUS53-TORSGF), northeastern Joplin | Named-city match, but excluded for lead: NOAA identifies a different storm circulation. |
| 22:17 | [New 0031](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222217-KSGF-WFUS53-TORSGF), includes Joplin | Same storm according to NOAA; named geography and issue gate pass. |
| 22:30 | [Continuation 0031](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222230-KSGF-WWUS53-SVSSGF) | At cutoff in minute-resolution archive. Radar indication and a history of funnel cloud, not the later spotter confirmation. The encoded polygon differs from 22:17. |
| 22:39 | [Continuation 0031](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222239-KSGF-WWUS53-SVSSGF) | Later issue, reporting a spotter observation at 22:34. The 5-minute gap separates described observation and issue, not personal warning receipt. |
| 22:42 | [Continuation 0030](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222242-KSGF-WWUS53-SVSSGF) | Later report names Joplin; it does not retrospectively make the original 0030 a warning for the target circulation. |
| 22:48 | [New 0032](https://mesonet.agron.iastate.edu/api/1/nwstext/201105222248-KSGF-WFUS53-TORSGF) | Later warning with separate identifier and area; excluded at the cutoff. |

## Verification targets and their limits

The [NWS Central Region assessment, chronology (PDF p.23)](https://www.weather.gov/media/publications/assessments/Joplin_tornado.pdf#page=23) attributes only 0031 of the two early warnings to the storm that struck Joplin. Its estimated touchdown at 22:34 UTC, western-suburb entry near 22:36 and crossing of Schifferdecker Avenue near 22:38 are three different endpoints: 17, 19 and 21 minutes after 22:17. The [NIST investigation](https://doi.org/10.6028/NIST.NCSTAR.3) likewise gives a 22:34 report of touchdown, and describes a police observation of city entry at 22:38. That account does not equate the police observation to the NWS estimate for the western suburbs. These are source-specific issue-to-event intervals, not personal lead time, skill estimates or a measure of warning effectiveness.

[NOAA Storm Events 296617](https://www.ncei.noaa.gov/access/storm-events-database/event-details/296617) describes a Jasper County component based on a survey. Its indexed start of 16:40 **CST−6** is 22:40 UTC, not the CDT conversion and not a new estimate of initial touchdown. Direct retrieval timed out; use the indexed result only for catalog semantics. The [surveyed severity map (assessment PDF p.7)](https://www.weather.gov/media/publications/assessments/Joplin_tornado.pdf#page=7) is later damage evidence, not the warning polygon or a decision-time wind measurement. NOAA describes the full path as covered by the union of 0031 and 0032; this is not proof that the first polygon alone covered the surveyed path. No vector overlap or damage area was computed. Keep timing, warning geography, surveyed damage and path detail separately versioned.

## Reproduction and next test

The [index selection](WINDOW_IDS.txt), response sizes and digests, P-VTEC strings and scoped coordinate strings are in the [ledger](WARNING_LEDGER.csv). The original index, full texts and federal reports are not bundled; [access receipts](ACCESS.tsv) and stable URLs identify sources. `python -I -S extract.py RAW_DIR | cmp WARNING_LEDGER.csv` reproduces the exact ledger from the 12 raw text responses named by ID. `python -I -S verify.py | cmp CHECK.txt` independently checks UTC normalization, cutoff and warning lineage, polygon-version inequality and the separately labeled chronology. The NWS PDF bytes were authenticated by digest; no native survey vector was obtained and no property/injury/funding labels were used.

A follow-up can lock an untouched set of tornado episodes and retain warning-specific geometries matched to independently verified survey versions. It must explicitly distinguish original-warning coverage from the union of later warnings. No FY2025 access, Track A change, financial model claim or package replacement.
