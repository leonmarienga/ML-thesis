# Caldor: an acquisition-order wildfire perimeter baseline

**Status:** executed on a versioned physical archive; independently parsed and arithmetically checked. RQ2 / wildfire severity. One 2021 incident, 21 geometries, 20 adjacent transitions. Not an independent set of 20 fires, a decision-time validation, or a FEMA funding study.

## Provenance and access

- [FireBench Caldor v2026.3, Zenodo DOI 10.5281/zenodo.23383592](https://zenodo.org/records/23383592), published October 15, 2026. The 697,419,120-byte ZIP is advertised with MD5 `b1628aeb1491a848f5661ccdeecb0473`; **we did not download or verify the full ZIP**. Two HTTP 206 ranges (2,824,363 bytes total) suffice for the packaged NIFC source note and the KML data and directory. SHA-256 of each range is pinned in `acquire.sh`; each dated member was ZIP-CRC checked and SHA-256 inventoried. No HDF5, weather, MTBS, or damage-raster data were read.
- The [producer methodology and documented periods](https://firebench.readthedocs.io/en/develop/benchmarks/California/01_Caldor.html#infrared-fire-perimeters) identify NIFC NIROPS incident `CA-ENF-024030_Caldor`. The producer extracted interpreted perimeters and derived observation times from imagery reports. We did not inspect the original imagery reports or measure when a decision-maker first saw any perimeter. This study works from the processed KMLs and versioned member labels, not the NIFC delivery system. The source note at `v2026.3/DATA_LICENSES/NIFC.txt` was read; raw KMLs and the benchmark ZIP are not republished here.

## Geometry and baseline

Time-sort the 21 dated members; do not score the first observation against itself. At each next acquisition fix the prior perimeter as the persistence prediction. This is a variable-interval historical comparator, not a 24-hour forecast or an online system that knows the next acquisition time. Parse exterior and interior rings, transform longitude/latitude to area-preserving NAD83 / Conus Albers (EPSG:5070), repair invalid individual projected polygons before union, and keep all polygonal parts without using any target to construct the prior geometry. Six individual component repairs across five snapshots. A second XML reader and the OGR KML driver generated matching rows; both use the same GDAL/PROJ/GEOS spatial engine. Node independently checks clock arithmetic, area identities, and persistence metrics from exported rows. Archive-byte replay on a second retrieval gave identical output.

| Quantity | Result |
|---|---:|
| First and last processed perimeter area | 53,465.18 and 219,721.95 acres |
| Min and max adjacent acquisition gap, interpreting suffixes literally | 127 and 4,372 minutes |
| Mean absolute persistence area error | 8,312.84 acres |
| Mean persistence Jaccard (intersection / union) | 0.93258 |
| Mean adjacent polygon addition / removal | 8,419.08 / 106.24 acres |
| Adjacent pairs with both additions and removals | 20 / 20 |
| Sum of net area changes across these transitions | 166,256.77 acres |

High overlap on an already-large footprint is compatible with missing substantial new mapped area. The mean net-area error is not mean missed area: additions and removals coexist and can cancel in net acreage. The summed additions (168,381.61 acres) and removals (2,124.84 acres) count changes per transition, not unique spatial extent; removed area need not mean physically unburned land. The geometry-derived W1 change is consistent within one acre of the producer table's 166,256 acres; the table's acreage describes the change over W1 here, not the final perimeter area. We do not claim official score parity or compare other methods to the publisher benchmark. The rows are within one incident; neither sampling confidence intervals nor independent transfer gains are claimed.

## Clock finding

The member names carry 17 `07_00` suffixes and four `06_00` suffixes. On the two published W3 endpoints the `06_00` filenames correspond exactly to the producer's PDT table times **only when treated as offsets**: August 26 03:30−06:00 is 02:30−07:00; August 28 21:30−06:00 is 20:30−07:00. Treating all filename clock faces as PDT instead shifts those endpoints one hour. This comparison corroborates UTC equivalence for two anchors and does not authenticate the other acquisition times or establish any receipt clock. Do not “fix” the four members by forcing a common offset without preserving the original string and its interpretation.

Two adjacent gaps change (1,763→1,703 and 1,502→1,562 minutes); the observed order does not. A purely illustrative ≤26 h pairing filter changes 14→13 admitted transitions. The chosen persistence evaluation does not apply that filter. A follow-up fixed-horizon analysis must define tolerances before reading scores, preserve observation coverage, and not treat image time as receipt.

## Clean re-run

In this directory, with bash, curl, Python 3, GDAL Python bindings (tested GDAL 3.10.3, GEOS 3.13.1, PROJ 9.6.0), zoneinfo data, and Node:

```sh
bash acquire.sh sparse-caldor.zip
/usr/bin/python3 replay.py sparse-caldor.zip result
/usr/bin/python3 replay.py sparse-caldor.zip manual manual
cmp result/observations.csv manual/observations.csv
cmp result/pairs.csv manual/pairs.csv
cmp result/observations.csv observations.csv
cmp result/pairs.csv pairs.csv
node verify.mjs result
```

The generated sparse ZIP contains holes for the unacquired members and must **not** be unpacked as a full archive. Next: keep Caldor as a locked case, verify source support and overlapping NIROPS lineage in a multi-fire archive, and use disjoint events with harmonized windows before testing physical or hybrid forecasting gains. No Track A, FY2025, trained model, or sealed review-package changes.
