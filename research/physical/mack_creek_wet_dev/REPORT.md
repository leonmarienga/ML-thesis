# Mack Creek wet-window development check

The [dry-window audit](../mack_creek_dev_export/REPORT.md) checked source keys. Here two rainfall-only selection rules were frozen before retrieving any new discharge. The primary [intense-hour rule](PROTOCOL.md) found **no eligible hour** in the already designated WY2020 development logger export. This rejects the particular blank-flagged, complete-hour rule at 10 mm in that file; it is not a basin climatology result or proof all hours were observed. The separate [20 mm day rule](FALLBACK.md) selected the first eligible day, October 19, 2019, with **30.00 mm**. On that selected day the maximum recorded hour totaled 6.00 mm and the maximum quarter-hour 2.80 mm; those are separate extrema. A uniform quarter-hour split of the hourly series could not exceed 1.50 mm. This is a measured input-resolution contrast, not evidence of a superior runoff model.

Using the [provider’s public raw FLOW query](https://andlter.forestry.oregonstate.edu/data/flow/Default.aspx?get=hf00401), requested start 20191019 and end 20191021 for both GSWSMA and GSWSMF. Matched both components to the [GSMACK 2020 logger](https://andrewsforest.oregonstate.edu/sites/default/files/lter/data/weather/portal/GSMACK/data/gsmack_114_5min_2020.csv) on **576 unique naïve five-minute labels**, from October 19 00:05 to October 21 00:00. All component flags are A, and the exported ratings are main code 35 and fish code 34. The [HF004 dictionary](https://andrewsforest.oregonstate.edu/data/datacatalog/HF004) defines archived code 36 as the sum of codes 34 and 35. This verifies support for the algebra, not parity with separately archived GSWSMC bytes or the release vintage of the query. Component-sum flow ranged 3.922–13.427 cfs and had its first maximum label at 05:55 October 19. This label is not a proven response lag or travel time.

The two days have 30.00/7.80 mm of corrected precipitation. All 48 hourly sums exactly match their 192 constituent quarter-hour sums. Actual source digest and summary receipts are in [audit.json](audit.json); no raw data are republished. Failed primary selection is retained in [hour_exit.txt](hour_exit.txt). For replay obtain the three public data objects as above; save the two flow objects as `main.csv` and `fish.csv` and use:
 
```sh
sha256sum -c PROTOCOL_LOCK
sha256sum -c FALLBACK_LOCK
python -B select_window.py logger.csv  # expected no eligible hour; exit 1
python -B select_day.py logger.csv
python -B wet_audit.py logger.csv
```

The audit was byte-stable across two runs. This one wet development window is not independent validation. The logger’s absolute offset and receipt clock, basin-wide phase, and byte parity with rated combined-outlet records are not established; blank rain flags are a local rule, not a claim of provider certification. No operational, funding, or human-effectiveness conclusion. No model fit, held evaluation data or FY2025 outcomes; frozen baseline unaffected.
