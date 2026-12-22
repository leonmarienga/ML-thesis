# Tarboro: flood-warning updates and historical crest outcome provenance

**Documentary and paired arithmetic checks, not live validation.** [USGS station 02083500](https://waterdata.usgs.gov/monitoring-location/USGS-02083500/) and [NWS TARN7](https://water.noaa.gov/gauges/tarn7) identify the same Tarboro stage site. Do not use the separate Princeville landward high-water marks as the gauge value.

The [NWS Floyd service assessment](https://preview.weather.gov/media/publications/assessments/floyd.pdf#page=50), Appendix F, preserves four Tarboro crest updates. Its comparison reference is about 41.5 ft at 15:00 EDT September 19, 1999. Clock arithmetic reproduces all four listed lead times to that approximation, and signed forecast-minus-reference errors preserve the second row's issued range.

| Recorded issue (September 1999 local) | Forecast stage (ft) | Difference (ft) | Approximate issue-to-crest |
| --- | ---: | ---: | ---: |
| 15th 14:09 | 26 | −15.5 | 96h 51m |
| 16th 09:40 | 33–34 | −8.5 to −7.5 | 77h 20m |
| 16th 22:04 | 34 | −7.5 | 64h 56m |
| 17th 20:00 | 38 | −3.5 | 43h |

Appendix F includes only warnings/statements with new crest values or times and notes outages. This is a selected sequence within one event; improvements at shorter lead are neither four independent forecasts nor evidence about all messages. The assessment's record summary elsewhere gives 41.51 ft with a September 20 date, while the [USGS Floyd reconstruction](https://pubs.usgs.gov/wri/wri004093/flooding.html) uses September 19. Preserve the disputed clock and the approximate reference instead of replacing Appendix F's times silently. The [USGS annual statistics](https://pubs.usgs.gov/wdr/2005/wdr-nc-05/pdf/02083500.2005.sw.pdf#page=2) distinguish the daily mean 70,500 cfs from the calculated peak 70,600 cfs. Neither describes a timestamp of data delivery.

The [USGS Matthew study table](https://pubs.usgs.gov/of/2017/1047/ofr20171047.pdf#page=16) lists 36.29 ft and 41,700 cfs at Tarboro on October 12, 2016. The [same report’s Princeville section](https://pubs.usgs.gov/of/2017/1047/ofr20171047.pdf#page=28) reports the same stage and date but **42,500 cfs**, a difference of 800 cfs. One cannot certify either discharge solely by selecting a preferred table or assuming the larger one is a revision. That section's 45.61 ft water-surface elevation minus 36.29 ft gauge stage gives an implied 9.32-ft offset, matching the [NWS historical map example](https://www.weather.gov/media/water/David_Ford.pdf#page=47). The current USGS page's 9.2-ft site altitude is not a certified replacement datum correction for these records. The same report documents separately surveyed landward marks and warns that some other marks were not peak indicators. No state of specific routes, communities or emergency facilities is inferred from a gauge crest.

Run `node research/physical/tarboro_crest_provenance/check.mjs`; hosted replay used date arithmetic and an independent minute count. A credible next flood test needs original warning texts or forecast files, synchronized same-datum observations, and exact discharge vintage/qualification reconciliation. Current evidence is sufficient for a retrospective stage-update example only. No end-user receipt, local warning impact, verified second-event forecast, independent funding label, or model promotion. Frozen Track A, FY2025 records and sealed archive untouched.
