# FEMA redisplay: the Montpelier chart contains data newer than its forecast issue

The [FEMA National Watch Center Daily Operations Briefing](https://content.govdelivery.com/attachments/USDHSFEMA/2023/07/11/file_attachments/2550792/FEMA%20Daily%20Ops%20Briefing%2007-11-2023.pdf#page=8) is a public federal document, not a recipient log. Page 8 is a confirmed **different** forecast edition from the [July 10 NWS screenshot](../montpelier_202307_aar/REPORT.md). The archived PDF is 2,428,732 bytes, hash in [SOURCE_SHA256.txt](SOURCE_SHA256.txt), with three visibly separate hydrographs.

| July 11, 2023 label | Local time | UTC |
| --- | --- | --- |
| MONV1 forecast edition, legend issue | 03:55 EDT | 07:55 |
| MONV1 latest blue observation in graph, 20.58 ft | 05:45 EDT | 09:45 |
| MONV1 chart generation, legend | 06:46 EDT | 10:46 |
| FEMA deck cover | 08:30 ET | 12:30 |
| Downloaded PDF metadata, creation and modification | 08:58:18 −04:00 | 12:58:18 |

The forecast issue is 16 h 47 min later than the July 10 chart's issue. The blue sample displayed in the new chart is **110 minutes newer than its purple forecast issue**, and the graph was created 171 minutes after that issue. Treat the blue point as a later sampled value, not an input known at 07:55 UTC. The archived PDF's metadata is 28 min 18 sec after the deck's cover time; neither clock authenticates the actual briefing start, dispatch, public posting, or receipt. No exact release or receipt clock is admitted.

The MONV1 panel is the upper right plot and shows 20.58 ft. The 15.75-ft sample at the same nominal observed time belongs to the lower right Center Rutland panel, **not** MONV1. Reading the panel's station label prevents cross-gauge contamination. The 20.88-ft annotation on the blue line is not a certification of the event peak; the purple 20.3-ft label is not scored against the last preceding blue sample. Neither chart panel supplies an observation feed timestamp.

Independent checks re-extract all three original image objects, verify both raw PDF metadata dates and the physical cover, and replay times using both a fixed −04:00 offset and IANA July civil time. Chart labels were transcribed from the figure, not inferred from OCR. To replay, download the exact PDF linked above as `BRIEF.pdf` and run `python -B -I -S verify.py | cmp CHECK.json`. This confirms a version and a time-admission counterexample, not warning skill, actual humanitarian action, funding evidence, or more than one event. Frozen Track A, reserved outcomes and the sealed supervisor-review package remain unchanged.
