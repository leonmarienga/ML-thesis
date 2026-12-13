# Lucky Hills field-data gate: catchment geometry before storm pairing

**Result.** USDA-ARS Lucky Hills Flume 104 is a credible field-transfer candidate for the preceding fictional soil-recovery study, but no storm is admitted yet. The present geometry provides better leads than station-name matching. Rain gauge RG384 is inside GIS unit 104, while the historically used RG83 and the co-located RG183 fall in adjacent unit 103. NASA soil node 1502 is in unit 102, a documented nested branch of 104. These are useful spatial distinctions, not evidence that any one instrument represents the full drainage area.

## Instrument and spatial scope

The [USDA-ARS instrument dashboard](https://usdaars.maps.arcgis.com/apps/dashboards/b91c80e5e0d24ce384e2c8ebeb4406e7) uses a [public web map](https://usdaars.maps.arcgis.com/home/item.html?id=846fe359179b4058a58b0564895b91d2) with separately keyed point and polygon layers. Their query responses were projected to NAD83 / UTM zone 12N (EPSG:26912).

| Candidate | Point lies inside tested GIS unit | Distance to Flume 104 | Admission status |
| --- | --- | ---: | --- |
| RG104 | 104, only 2.416 m inside its boundary | 29.069 m | Rain gauge and flume share a number, not an instrument ID within a common type. Listed digital period starts 2016; rain coverage and coordinate uncertainty not checked. |
| RG384 | 104, 6.801 m inside its boundary | 175.853 m | Independent rain-gauge lead; listed digital period starts 2000. |
| RG83 / RG183 | 103, same stored coordinates | 284.801 m | Historically used RG83 can be an informative neighboring gauge. Co-location is not proof that 83 and 183 are exchangeable across time. |
| SoilSCAPE node 1502 | 102 | 166.594 m | One soil profile in a documented nested branch, not a whole-catchment observation. |
| LHMet / LHTrench | Outside all four tested units | 289.174 m / 271.110 m | Nearby auxiliary leads. Do not assume sample coverage, depth or homogeneity. |

The GIS polygon labeled 104 has a projected planar area of **22,554.56 m²**, not the Flume 104 metadata's **11.2 acres** (45,324.79 m²). Flume 104's point is 3.147 m outside that polygon, so an inside-only outlet join would also be brittle. The [USDA conference paper](https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/1488.pdf#page=2) explicitly identifies 102 and 106 as nested within the 104 drainage network. The three GIS polygons do not overlap in area and touch along the 102–104 and 104–106 borders. Their projected sum is **43,691.43 m²**, about **3.6% below** the catalogued drainage acreage. This is consistent with a distinction between incremental GIS units and outlet drainage area. It does not certify the sum as the exact historical contributing area, nor is the layer's stored area field the recomputed UTM area.

## Temporal and data gate

The [SoilSCAPE V2 collection](https://doi.org/10.3334/ORNLDAAC/2049) returned seven Lucky Hills catalog entries in a bounded CMR search. For node 1502, granule `G2736781966-ORNL_CLOUD` carries a 30-minute filename and catalog coverage 2022-08-15 to 2023-02-03, whereas the site-level documentation lists a 2021-08-15 start. Use the exact granule and verify its NetCDF time coordinate, depths, quality flags and gaps before selecting dated cases; the workflow has not authenticated or downloaded the protected measurements. The [public checksum](https://data.ornldaac.earthdata.nasa.gov/public/eos_land_val/SoilSCAPE_V2/data/soil_30min_LuckyHills_AZ_n1502.nc.sha256) is `ccef6948996456dcbd479eb502fa1d0eabc953b806a3c3d855cbcb39081f40d03f1e`, a published identifier—not a verified local measurement-file hash.

Select cases from timestamp-complete rain coverage before reading runoff values. Confirm breakpoint timestamps and timezone, distinguish absent events from no runoff, and use past-only soil samples with a fixed latency and no forward fill across gaps. Match to independently archived hydrographs if the same windows exist. Compare antecedent rainfall and measured moisture separately; neither alone captures the modeled Horton recovery parameter. The [USDA data-use page](https://www.tucson.ars.ag.gov/dap/data_use_agreement.htm) describes agency review and attribution expectations; confirm arrangements with the author and supervisor before external contact or a release relying on results. This audit read only catalog metadata and geometry. No storm rainfall, runoff or soil-water readings, field scores, funding or FY2025 outcomes were opened.

## Verify the metadata audit

`python3 -I -B geometry.py . > fresh.json && cmp fresh.json RESULTS.json` checks the two raw ArcGIS responses by digest before computing typed joins and projected geometry. Two outputs matched byte-for-byte. A separate GDAL/SQLite calculation reproduced all 40 point classifications, boundary distances and projected areas and checked the polygon relationships. The archived CMR entries are discovery metadata, not measurement samples. All reported distances are grid distances from reported points, not location accuracy.
