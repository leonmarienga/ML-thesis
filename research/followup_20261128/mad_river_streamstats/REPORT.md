# StreamStats does not resolve the Mad River outlet at the registered coordinate

**The exact alternative returned HTTP 200 but failed the basin-area gate.** The [USGS StreamStats feature-only request](https://streamstats.usgs.gov/ss-delineate/v1/delineate/features/VT?lat=44.2772802069541&lon=-72.742616335986) used the published WGS84 coordinates of [station 04288000](https://waterdata.usgs.gov/monitoring-location/USGS-04288000/). The GeoJSON pour-point is an exact echo of those coordinates, not evidence of a verified snap or independent outlet position. The split-catchment polygon was the only nonempty area component; the adjacent upstream catchment and upstream basin were both empty.

| EPSG:5070 geometry | Area (km²) |
| --- | ---: |
| StreamStats split polygon | 0.423926 |
| Earlier NLDI whole polygon | 364.425859 |
| Intersection | 0.423926 |
| StreamStats-only area | 0.000000 |
| NLDI-only area | 364.001932 |

The split covers only **0.118%** of the published 139 mi² nominal drainage area, far outside the locked 3% tolerance. We reconciled union-related arithmetic in two directions and reproduced the receipt byte for byte. This proves the returned polygon is not a sufficient contributing-area mask, not that the provider's broader workflow is faulty. The [provider's API specification](https://streamstats.usgs.gov/ss-delineate/openapi.json) v1.2.0 says the service can return empty upstream parts off its designated stream network or in a headwater setting; the exact reason for these empty components is not verified. An exact match to the metadata coordinates alone did not resolve that ambiguity. The whole NLDI mask still cannot stand in for an exact outlet mask from its [earlier split failure](https://github.com/leonmarienga/ML-thesis/blob/628c78670921ab4d6459e3392e746da5ec39b333/research/followup_20261128/mad_river_basin/REPORT.md).

This comparison is between provider delineation workflows, not independent terrain observations. No point nudge, GAGES-II replacement, raster values, model comparison, event-time contributing-geometry attestation, regulation inference, federal funding records or FY2025 outcomes. A later study would need a documented, independently checked reach/stream-cell association or a gauge-keyed published mask; it should be preregistered separately.

Protocol locked before the exact query at 06:13:35 UTC. The OpenAPI specification inspected locally had SHA-256 `68c7e435ec04555cba02e7990d9e9870e3733fa74c8476d8b79a4c1b61919663`. Raw GeoJSON by the provider is preserved here. Run `sha256sum -c SHA256SUMS`, then `python -I -B verify.py ../mad_river_basin` with GDAL/OGR bindings and the exact `whole.json` from the NLDI checkpoint. These tests leave the existing review archive unchanged.
