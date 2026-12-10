# Hurricane Ian: a subscriber clock for early FEMA briefing links

**New provenance:** Data Liberation Project's public RSS history preserves precise timestamps for 31 daily FEMA briefings from the September 29, 2022 DR-4673 declaration date through October 29. The project's documentation describes these as subscriber email receipt times; the converter actually carries forward the upstream feed's date field and the attachment URL. The matching timestamp, title and URL on every row were independently re-read from the project's preserved initial RSS snapshot. This materially improves timing evidence for one subscription channel while leaving public availability and exact historical PDF bytes unresolved.

| Day after the declaration's UTC calendar date | Cutoff (UTC) | Calendar-date inclusive catalog | Subscriber-feed clock | Archived Git clock |
| --- | --- | ---: | ---: | ---: |
| 1 | Sep 30, 13:00 | 2 | 1 | 0 |
| 1 | Sep 30, 14:00 | 2 | 2 | 0 |
| 7 | Oct 6, 13:00 | 8 | 7 | 0 |
| 7 | Oct 6, 14:00 | 8 | 8 | 0 |
| 30 | Oct 29, 13:00 | 31 | 31 | 0 |
| 30 | Oct 29, 14:00 | 31 | 31 | 0 |

These are counts of the same 31 **briefing records**, not counts of assignments, feature sightings, unique storms, or evidence of real analytical receipt. The fixed comparison hours are illustrative, not claimed declaration times. The exact October 6 PDF attachment path used in the previously inspected briefing map appears at **13:13:00 UTC** in the subscriber feed, after 13:00 and before 14:00. The September 29 exact link is recorded at 13:07:47 UTC and the September 30 link at 13:21:11 UTC. All 31 rows first appear in the same bootstrapped repository revision on November 17; the published Git history cannot itself demonstrate that the public could access these files at the tested cutoffs.

## Source lineage and acceptance decision

- [Pinned source history](https://github.com/data-liberation-project/fema-daily-ops-email-to-rss/blob/d667f1aa638384ad63e1f1698849e260273c8450/output/history.csv#L1-L32), blob `b09b41ce73eb6e2076cbded0bf66b8d7f7e5b0e9`; the checked-in excerpt contains only Sep 29–Oct 29, 2022 records and retains the source's CC0 metadata attribution.
- [Pinned bootstrap RSS](https://github.com/data-liberation-project/fema-daily-ops-email-to-rss/blob/351776b2a01fe4acfc418c8e314c6e21f09780cf/output/feed.rss), blob `e0cb197a38a8814c39c2ed0abb2dd9599f8900b6`; `git hash-object` matched the artifact, with 42 items in the bootstrapped feed, 31 in scope. It contains the same underlying capture, not a second independent clock.
- [Provider methodology](https://github.com/data-liberation-project/fema-daily-ops-email-to-rss/blob/d667f1aa638384ad63e1f1698849e260273c8450/README.md), [converter](https://github.com/data-liberation-project/fema-daily-ops-email-to-rss/blob/d667f1aa638384ad63e1f1698849e260273c8450/scripts/convert.py), and [history generator](https://github.com/data-liberation-project/fema-daily-ops-email-to-rss/blob/d667f1aa638384ad63e1f1698849e260273c8450/scripts/historify.py). The original mail headers are not provided; a current PDF at the same linked address is not proven byte-identical to what the email then exposed. The [FEMA declaration notice](https://www.govinfo.gov/content/pkg/FR-2022-10-25/html/2022-23146.htm) anchors only the declaration date.
- For the **publisher/subscriber receipt evidence** prospective extension, fix one intended recipient and cut time, catalogue by absolute timestamp, then verify each attached version and distinguish the printed operational status from what the bulletin reports. For an **external public analyst** strict release test, do not promote these subscriber timestamps into public clocks. Mapping symbols still need declaration and root assignment IDs. No forecaster was fitted and no funding outcome was inspected.

Run `python -I -B verify.py` for the tested table. For the full 31-row crosscheck, retrieve the pinned bootstrap RSS above (historical metadata only) and pass `--bootstrap-rss path`. Both executions with the bootstrap produced exact CSV SHA-256 `03b14775cc21b23f904dedc296e0f1e17090697da0a4946f455e3b84b1fdd7c7`. No raw mail access, FY2025 read, user outreach, or Track A modification.
