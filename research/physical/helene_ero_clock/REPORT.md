# Helene EROs: the same end time does not mean the same forecast window

The [NHC Helene report, Figure 46](https://www.nhc.noaa.gov/data/tcr/AL092024_Helene.pdf#page=102) presents nine WPC Excessive Rainfall Outlooks under one 24-hour heading. In the IEM decoded WPC record, eight of those panels match exactly on product issuance minute and day. Six of those eight match both endpoints. The final two cover only 20 and 11 hours of the 24-hour heading. The ninth panel has a **one-minute mismatch** (25 September 19:30 in the figure transcription versus 19:31 in the archive). It remains unmatched; do not silently round or infer which timestamp is authoritative.

| Figure 46 day and panel issue (UTC) | IEM product issuance | IEM valid start (all end Sep 27 12:00 UTC) | Shared minutes with figure heading |
| --- | --- | --- | ---: |
| D4 Sep 23 07:31, 19:48 | Exact | Sep 26 12:00 | 1,440 each |
| D3 Sep 24 08:12, 19:49 | Exact | Sep 26 12:00 | 1,440 each |
| D2 Sep 25 08:24 | Exact | Sep 26 12:00 | 1,440 |
| D2 Sep 25 19:30 | None exact; IEM D2 19:31 is a separate row | Sep 26 12:00 for IEM 19:31 | 1,440 for that separate row |
| D1 Sep 26 08:15 | Exact | Sep 26 12:00 | 1,440 |
| D1 Sep 26 15:15 | Exact | Sep 26 16:00 | 1,200 |
| D1 Sep 27 00:56 | Exact | Sep 27 01:00 | 660 |

Across all 11 IEM rows ending at the anchor, nine match both endpoints (including two Day 5 rows not shown in the figure and the 19:31 row). These are editions of one event, not independent disasters. No geometry, risk-category progression at specific places, or forecast score was evaluated.

## The choice of reference changes the meaning of lead

The [NHC messaging timeline, Figure 48](https://www.nhc.noaa.gov/data/tcr/AL092024_Helene.pdf#page=104) distinguishes a dam-release Flash Flood Emergency at 21:54 UTC September 26 and the first weather-driven Flash Flood Emergency at 07:39 UTC September 27. The clocks differ by **9 h 45 min**. The 00:56 product was issued **6 h 43 min before** the weather-driven endpoint but **3 h 2 min after** the dam-release endpoint. Neither difference is the time a person received a warning, the onset of flooding, or a measure of response effectiveness. The panel's approximate lead annotations are retained separately from computed minute differences.

## Provenance and reproduction

[Protocol](PROTOCOL.md) was locked at `93f51243d03fe76023fef9e0fb413b2ee639e0ad`. The NHC labels were transcribed from the web-indexed rendering at the cited official pages; direct PDF and WPC directory reads were refused in the checked environment, and the one-minute discrepancy could not be resolved from authoritative originals. The [IEM product schema](https://mesonet.agron.iastate.edu/request/gis/outlooks.phtml) distinguishes validity-start ISSUE, end EXPIRE, product issuance PRODISS and generalized CYCLE. Source: [fixed IEM query](https://mesonet.agron.iastate.edu/cgi-bin/request/gis/outlooks.py?type=E&d=1,2,3,4,5&sts=2024-09-22T00:00Z&ets=2024-09-28T00:00Z); download preserved SHA-256 `b421aaa06a9c4663612cff6ff1e3bc0cbd095a85da3f04f47fc55cf7ed48466a`; DBF SHA-256 `9b522bfd375acfff40e02d46a6ba356ed9247adfb8c12b11c50d4352522b493e`. A later generated ZIP can differ; do not substitute unchecked bytes. The preserved attribute-only CSV contains 139 rows (69 edition/window keys); two outside the target window have blank category and threshold and were not imputed.

Run `python3 -I -B evaluate.py iem.zip --attributes check.csv > check.json` on the exact source bytes, then compare against `ATTRIBUTES.csv` and `RESULTS.json`. Extract only the DBF into its own directory and run `ogrinfo -al -geom=NO path/to/archive.dbf > gdal.txt`, then `node verify.cjs check.csv gdal.txt check.json`. Two replays matched; the independent read matched every DBF attribute row and Node reproduced all 11 validity-overlap and lead calculations. The initial category-only parser rejected the two blank rows; the reviewed parser now keeps and identifies them. This admission work does not load observations, original recipient receipts, historical funding or FY2025 outcomes.
