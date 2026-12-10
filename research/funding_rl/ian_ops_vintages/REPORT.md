# Ian briefing revisions: differences hidden by day-only alignment

**Authentic comparison:** Two real operational-status changes would have been assigned to an earlier morning cutoff if the briefing cover time were used instead of the archived subscriber-feed clock. This is a concrete documentary example, not a real-time recipient study or a prediction result.

| Briefing edition | Ian-response page | Cover time UTC | Subscriber feed UTC | Reported Region VIII team location | Federal SAR coordination group status |
| --- | ---: | --- | --- | --- | --- |
| [October 5](https://content.govdelivery.com/attachments/USDHSFEMA/2022/10/05/file_attachments/2289120/FEMA%20Daily%20Ops%20Briefing%2010-05-2022.pdf#page=4) | 4 | 12:30 | 13:14:49 | Miami | Operational in Orlando |
| [October 6](https://content.govdelivery.com/attachments/USDHSFEMA/2022/10/06/file_attachments/2290587/FEMA%20Daily%20Ops%20Briefing%2010-06-2022.pdf#page=5) | 5 | 12:30 | 13:13:00 | Kissimmee | Operational in Orlando |
| [October 7](https://content.govdelivery.com/attachments/USDHSFEMA/2022/10/07/file_attachments/2292025/FEMA%20Daily%20Ops%20Briefing%2010-07-2022.pdf#page=4) | 4 | 12:30 | 12:55:15 | Kissimmee | Reported demobilized |

October 5 and 6 report an operational federal coordination group; the October 7 briefing separately reports that group demobilized and the White incident support team still deployed in Orlando. Do not collapse these two entities. HHS disaster medical assistance team count (7) and the presence of logistics teams at Maxwell remain unchanged across the three sampled bulletins. These reported deployments describe operational status; they are not signed FEMA assignments, stable root mission counts, beneficiary receipt, or a complete resource inventory. Florida emergency, Florida disaster, and Seminole tribal declarations are listed together on the response pages. Do not attribute all observations to DR-4673.

The exact link join uses [31 metadata records](../ian_briefing_receipts/REPORT.md) and converts local cover times for the three October dates using America/New_York, not a generic fixed Eastern time assumption. The nominal 08:30 ET cover timestamp differs from the subscriber-feed record by 44m49s, 43m00s and 25m15s. The cover time is not the dispatch, the event time, or the release time. The subscriber feed carries a receipt proxy from one collection path, not first public availability, confirmed reader reception, or proof of historical PDF-byte identity.

- On October 6 at 13:00 UTC the cover-clock assumption selects Kissimmee and the Oct 6 header's two DR-4673 amendments; the subscriber proxy selects October 5 (Miami, without those amendments in that edition's declaration-activity header). At 14:00 both select October 6. Nonlisting in a given header is not zero previous amendments.
- On October 7 at 12:45 UTC the cover-clock assumption selects the reported demobilization; the subscriber proxy still selects the previous operational status. By 13:00 both select October 7. Neither shows the exact time the unit changed status.
- On October 5 at 13:00 the subscriber rule has **unknown** within this locked three-edition slice, not “no deployment” and not proof that earlier briefings did not exist.

Run `python -I -B audit.py ../ian_briefing_receipts/CATALOG_20220929_20221029.csv`. Three exact attachment joins and 12 cutoff selections were checked; two runs produced identical CSV SHA-256 `78d75af91bfb998e729affd736eae4df75b36b849f1787a601d09c756b822726`. This is one storm and one producer; no causality, authenticity of receipt, dollar estimate, or model gain is claimed. No FY2025 outcomes or Track A edits.
