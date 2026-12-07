# Ahero rain-archive comparison on locked bridge-vicinity support

The dates were selected with knowledge of this March 2026 flood episode. Before reading precipitation values, the case was scoped to a fixed [native bridge-vicinity footprint](../d8_gate/REPORT.md), four exact CHIRPS3-GEFS issue/date archive keys and four final CHIRPS3 daily keys. See the [locked protocol](RAIN_PROTOCOL.md), [dates and sources](OBJECTS.tsv) and the metadata-only [affine precision gate](PRECISION_GATE.md). The footprint is a modeled catchment around a bridge proxy, not a surveyed drainage area or measurement station.

## Results

All eight exact rasters were retrieved and admitted with complete coverage of the 2,956.09-km² footprint. Values are area-weighted rainfall depths in mm, matched by date labels:

| Archived product | March 21 | March 22 | Two days |
|---|---:|---:|---:|
| CHIRPS3-GEFS, nominal March 18 cycle | 25.64 | 19.00 | 44.64 |
| CHIRPS3-GEFS, nominal March 19 cycle | 30.09 | 22.72 | 52.81 |
| Final CHIRPS3 SAT | 29.29 | 38.45 | 67.74 |
| Final CHIRPS3 RNL | 22.81 | 24.30 | 47.11 |

Both archived cycles are lower than both references on March 22. For the two-day total, the later archived field is closer to SAT (absolute difference falls from 23.10 to 14.93 mm) but farther from RNL (2.47 to 5.70 mm). The later-total difference itself changes sign depending on the reference: −14.93 mm relative to SAT and +5.70 mm relative to RNL. The two final daily partitions differ by 20.63 mm across these two days, so a single proxy would obscure this reference dependence. This is one selected episode and two dates, not four independent tests or evidence of a newer forecast's general skill.

The exact affine sensitivity changed none of these interpretations: the largest absolute difference from nominal-lattice weighting was 0.000101 mm. The independent integration verified all eight object means, four signed comparisons against both references and both two-day totals.

## Verification boundaries

This is a comparison of currently archived depths on the same geographical support, not an operational forecast validation. The March 18/19 nominal 00 UTC archive labels do not establish publication; the currently served C3G copies were modified July 19, and the final references carry November copy dates. UCSB's July 2026 transition to exclusive CHIRPS3-GEFS does not identify which March product was public. The final SAT and RNL products share the same pentadal amounts and allocate them to different daily templates; neither is exact station-clock ground truth or an independent replication. No recipient access, flood timing, passability, humanitarian need or funding result is inferred.

The [source note](PROVENANCE.md) links the product documentation. The [acquisition ledger](ACQUISITION.tsv) preserves exact HTTP statuses, observed copy metadata and SHA-256 digests. A fresh arithmetic replay needs those exact bytes, not merely the same names. Run `bash replay.sh BRIDGE_MASK.tif INPUT_TIFF_DIRECTORY` with Python, GDAL and NumPy. The D8 gate regenerates the mask and the [results](RESULTS.json) report each positive-area coverage check. The [independent calculation](INDEPENDENT.json) separately checks nominal and stored-affine means on the fixed native support. The [synthetic checks](TEST.txt) reject missing focus area, wrong scale and half-cell registration instead of treating missing rain as zero. No original rainfall rasters are redistributed.
