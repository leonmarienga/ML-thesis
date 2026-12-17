# Can a fixed drainage-area prior transfer between two hurricane flood episodes?

**Result:** On the one strictly admitted site pair, multiplying by drainage area made the Florence peak magnitude estimate worse than carrying over the upstream peak. This rejects uniform unit peak discharge for this pair in this event, not drainage-area scaling in general. No exponent was fitted or promoted.

The [locally time-ordered protocol](PROTOCOL.md) fixes Floyd (1999) for calibration and Florence (2018) as the held episode. USGS [WRI 00-4093, Table 3](https://pubs.usgs.gov/wri/wri004093/pdf/report.pdf#page=15) and [OFR 2018–1172, Appendix 1, Table 1-1](https://pubs.usgs.gov/of/2018/1172/ofr20181172.pdf) supply the [numerical pairs and flags](PAIRS.csv). Florence's report is preliminary. The full tables were retrieved via indexed federal PDF text; direct shell PDF downloads were denied, so no publisher-PDF byte hash is claimed. Protocol SHA-256 before opening tables: f8fe62c9732c2f6c454a9e7282a6807d31c4f7ab0e9377ad740d7e529e2f3219. This was locally sequenced, not an externally time-stamped preregistration.

* **Cape Fear, admitted:** Floyd had 37,500→40,000 cfs, then Florence had 87,400→76,700 cfs with the same 4,852→5,255 mi² drainage-area increase. Both stations are regulated by Jordan Lake. Peaks occurred on different days within each event; the sign change does not measure reach attenuation or the intervening water balance.
* **Waccamaw, excluded from strict fit/scoring:** Longs was not in the Floyd report. The later report records its Floyd peak, but also supplies the only verified downstream area. Freeland's Floyd reports differ by one day (September 20 versus 21) while matching discharge and stage. The exploratory fixed-rule comparison uses the later Longs area; it does not establish contemporaneous metadata or precise lags. The Florence Freeland peak stage comes from a post-event high-water mark, not proof of when its corresponding discharge was available.
* **Black Creek, excluded:** The specific McBee and Hartsville IDs were not listed in the Floyd table. No substitutions. Hartsville in the Florence report has some flow regulation.

| Florence strict | Prediction (cfs) | Absolute relative error | Absolute log error |
|---|---:|---:|---:|
| Carry upstream peak forward spatially | 87,400 | 13.95% | 0.130594 |
| Square-root area ratio | 90,957 | 18.59% | 0.170488 |
| Linear area ratio | 94,659 | 23.42% | 0.210383 |

The strict minimum of two Floyd pairs for a fitted exponent was not met. As a separate sensitivity, adding Waccamaw descriptively increased the pair count, not the independent event count: average absolute relative errors were 10.37%, 18.84%, and 37.79%, with mean absolute log errors 0.100415, 0.172632, and 0.315085, respectively. There was no exploratory fit. The Python scorer generated nine rows across the strict and exploratory scopes; an independent Node arithmetic check agreed on all nine within reported precision. Run `python score.py` and compare to [SCORES.csv](SCORES.csv).

At most, these observations motivate physically conditioned pooling: test unregulated and regulated gauges separately, use event-specific precipitation and storage information, and require provenance and dating for same-site observations. Comparing one held hurricane with upstream *event peaks* is not prospective hydrology validation, a synthetic training gain, a route-passability estimate, or FEMA funding prediction. No FEMA outcomes, participant work, Track A modifications or package changes.
