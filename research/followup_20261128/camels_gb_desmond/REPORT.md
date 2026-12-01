# CAMELS-GB v2: Storm Desmond archive intake at Eden at Sheepmount

**Result: data coverage accepted for a retrospective process pilot, not a scored model test.** The [UK National River Flow Archive station](https://nrfa.ceh.ac.uk/data/station/spatial/76007) identifies Eden at Sheepmount as 76007. Following the [before-download lock](LOCK.md), the exact [EIDC hourly object for 76007](https://catalogue.ceh.ac.uk/datastore/eidchub/9a46d428-958f-4ac1-86eb-94eee70c0955/Catchment_Timeseries/hydro-meteorological/hourly/camels_gb_v2_hydromet_hourly_timeseries_76007_19901001-20221001.csv) was retrieved. Server headers record 16,198,844 bytes, ETag `"68f76521-f72cbc"` and last modification on 21 October 2025. The SHA-256 is `a518584f87fc44d2f0fba23237013ab5769bb69e196309ea6fc1628ac825a30a`. Neither server time denotes operational publication or observation receipt in 2015.

## Coverage findings

- The station file has continuous hourly UTC labels covering 280,512 rows. The fixed 4–8 December 2015 window has 120/120 hourly marks with both gridded catchment precipitation products, specific and volumetric discharge, and observed level present. All selected numeric fields are finite and nonnegative. The raw hourly discharge and level flag both equal 0 in all 120 rows. This records source codes only, not independent hydrometric approval, exact rating validity, or confidence in the flood peak. Provider QC for level is less extensive than for flow.
- A separate CSV-column check confirmed the 120 selected rows, five nonempty measurement fields and both raw flag counts. No observed quantities, extrema, model fits or scores are emitted by the audit. The file is not redistributed with this report.
- [Data paper, §3.2](https://essd.copernicus.org/articles/18/4345/2026/essd-18-4345-2026.html#section3) describes prior-hour precipitation and next-hour flow labeling. At 10:00 UTC the published hourly flow averages the four quarter-hour measurements 09:15, 09:30, 09:45 and 10:00. This is not a native peak timestamp. [UK-Flow15](https://catalogue.ceh.ac.uk/documents/211710ac-f01b-4b52-807f-373babb1c368) supplied discharge to the hourly product; it can verify resampling, not constitute a second independent event. The [local flood investigation](https://www.cumberland.gov.uk/sites/default/files/2024-08/section_19_flood_investigation_report_carlisle_-_2015_0.pdf#page=9) reports a peak with a different temporal definition, not the hourly mean.
- The products are retrospective observed-forcing estimates. They do not have proven as-issued rainfall or public release/receipt time. Using observed rain during the response as if known before the storm would change the estimand and leak information.

## Reproduction and scientific gate

Download the exact station object to `station.csv`, retaining the publisher attribution. Run:

```sh
sha256sum -c lock.sha256
sha256sum -c station.sha256
python -I -S audit.py | cmp - receipt.json
```

The code fails closed on different station bytes. Before a fit or score, freeze a chronology and event-group split, a second catchment/storm validation set, reference baseline(s), prior/use of side inflow and initial state, valid time support, and a quality screen including high-flow extrapolation. This acquired station/event is a discovery intake, not a blinded external model-confirmation result. No data from frozen Track A, reserved FY2025 declarations, or monetary outcomes were accessed.

**Data attribution:** [Coxon et al. (2025), CAMELS-GB v2, NERC EDS EIDC](https://doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955), Open Government Licence. Contains data supplied by UK Centre for Ecology & Hydrology, British Geological Survey, Environment Agency, Natural Resources Wales and Scottish Environmental Protection Agency.
