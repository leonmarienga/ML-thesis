# Simpson Road: archived warning editions confirm two different issue markers

**Status:** authentic archived bulletin payloads recovered and checked. Separate acquisition complements the [agency slide and clock audit](../simpson_fire_clock/REPORT.md). It resolves the earlier missing public text/headers, not original delivery or exact first public availability.

Downloaded the [Iowa Environmental Mesonet FRWOUN ZIP](https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?pil=FRWOUN&fmt=zip&sdate=2023-03-31T00:00Z&edate=2023-04-01T00:00Z&limit=100) for the one UTC day, using its [documented public archive API](https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?help). The archive returned four NWS Norman fire-warning editions (query limit 100); do not assume perfect archive coverage. Exact 4,915-byte response and four payload checksums are preserved. ZIP timestamps are archive packaging metadata, not historical publication dates. Filenames matched the converted display times; they are not independent receipt times.

| Bulletin location key | Action in body | Body clock UTC | WMO heading UTC | Geographic code purge time |
|---|---|---:|---:|---:|
| Southern Logan County, OKZ019 | Issued | 19:11 | 19:13 | 20:45 |
| Oklahoma County, OKZ025; Bryant/Hefner vicinity | Issued | 19:25 | 19:28 | 21:00 |
| Lincoln County, OKZ026; northwest of Chandler | Issued | 20:35 | 20:37 | 22:00 |
| Southern Logan County, OKZ019 | Continued | 20:37 | 20:38 | 22:00 |

The first Logan County text aligns with the Seward location and 14:11 CDT issuance shown in the agency retrospective. The other two county issues are not continuations of the Simpson Road warning. County codes alone are insufficient to link fires; in this case the continuation's action, geography (I-35 between Edmond and Guthrie), close timing, and four of five matching vertices support the lineage. The fact that the body heading uses 19:11 while its WMO marker says 19:13 is preserved rather than “corrected.” Between these two times a body-clock gate sees the first edition but a gate requiring both printed markers does not. At 20:37 the same discrepancy occurs for the continuation until 20:38. Requiring both is a conservative *text-marker* convention, not a guaranteed issue/delivery bound. An EAS activation request is not evidence that EAS activated or that any named decision-maker received it. The geographic code purge is not a fire-end time.

The continuation changes the third vertex from (35.72°, −97.37°) to (35.72°, −97.41°), with the other four unchanged, and its geographic code purge moves 75 minutes later. In integer hundredth-degree coordinates the shoelace twice-area changes 386→390; these are angular grid units and not ground area or area burned. Its geometry is not the earlier forecast perimeter or an empirical burn outcome. This episode supplies authenticated archived content, not forecast validation or a FEMA label.

**Replay**: `python3 replay.py > replayed.json && cmp results.json replayed.json && node check.cjs`. Python pins the whole ZIP, computes per-member SHA-256 and interprets printed values. Node reads the members separately via `unzip`, checks the clock/zone fields and six cutoffs, and computes both areas independently by triangles. Neither authentic recipient logs nor spread-run bytes were available, so no case was admitted for decision-time skill scoring. Frozen Track A, FY2025 outcomes and the review edition were not touched.
