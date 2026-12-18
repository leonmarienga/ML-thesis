# Ahero evidence ledger: rainfall inside a forecast bulletin is not the forecast

Four original Kenya Meteorological Department editions were checked for page 1 issue/validity and page 3 observation headings. These document reported station rainfall windows during the March 2026 Nyando evidence case; no amount, station identity or recipient timestamp is admitted. The chart headings are from the publisher; the zone interpretation is inferential (Kenya local civil time, UTC+03:00, consistent with the sunrise/sunset table on page 2), not an explicit offset in the issue line. The machine-readable ledger therefore labels issue time nominal.

| Edition | Stated local issue | Stated local forecast validity | Separate local reported rainfall window |
| --- | --- | --- | --- |
| [March 21](https://meteo.go.ke/documents/3001/Daily_Weather_Forecast_valid_21st_March_2026.pdf) | March 20, 15:00 | March 20–21, 21:00 to 21:00 | March 19–20, 09:00 to 09:00 |
| [March 22](https://meteo.go.ke/documents/3004/Daily_Weather_Forecast_valid_22nd_March_2026.pdf) | March 21, 15:00 | March 21–22, 21:00 to 21:00 | March 20–21, 09:00 to 09:00 |
| [March 23](https://meteo.go.ke/documents/3008/Daily_Weather_Forecast_valid_23rd_March_2026.pdf) | March 22, 15:00 | March 22–23, 21:00 to 21:00 | March 21–22, 09:00 to 09:00 |
| [March 24](https://meteo.go.ke/documents/3010/Daily_Weather_Forecast_valid_24th_March_2026.pdf) | March 23, 15:00 | March 23–24, 21:00 to 21:00 | March 22–23, 09:00 to 09:00 |

Each observation interval ends six hours before the printed bulletin issue time, and forecast validity starts six hours after that issue time. Those offsets are **not** evidence of publication latency, warning lead or end-user receipt. Even under the local-time interpretation, each 24-hour station interval spans 18 hours of its starting UTC calendar day and six of the next. The split describes elapsed time, not a division of measured rainfall. It cannot be used to split a daily gridded amount in proportion to hours. There is also no spatial match established between a chart station and the earlier [CHIRPS footprint comparison](https://github.com/leonmarienga/ML-thesis/blob/1ef5be70dec1082ef02018012c0353086211433d/research/authentic/ahero_sampling_support/rain_archive/REPORT.md).

**Admission decision:** archive the editions and clocks as authentic documentary context for one development episode. Do not treat a chart omission as a zero. No point depths were transcribed, and graph labels do not identify instruments or station epochs. Require native station code, coordinates, measurement/quality metadata and subdaily observations or a genuinely matched integration window for quantitative comparison. Require a separately verified issue/receipt chain for decision-time use. A qualitative Kisumu forecast is not a numerical bridge warning, route observation or household demand estimate. This ledger does not introduce any FY2025 funding outcome.

Run `python verify.py` for chronology and support arithmetic; the check does not repeat reading the original charts.
