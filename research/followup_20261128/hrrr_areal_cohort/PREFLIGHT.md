# Outcome-blind rainfall inventory and spatial support

The [locked design](PROTOCOL.md) remains unchanged. All eight named families have both forecast range candidates and the expected Stage IV tar admitted by **metadata only**. The 24 object headers, 16 forecast indexes' digests, interval labels, offsets and archive timestamps are recorded in [inventory_receipt.json](inventory_receipt.json). No rainfall fields or scores for these eight families were obtained in this preflight. A HEAD/index pass does not verify the messages, weather coverage, or operational receipt.

The [author’s GSHHG v2.3.7 shapefile archive](https://www.soest.hawaii.edu/pwessel/gshhg/gshhg-shp-2.3.7.zip) supplied the exact 16 intermediate vector members in 5,502,933 transferred bytes, via bounded verified 206 ranges instead of 149,157,845 full bytes. ZIP CRC and member SHA-256 receipts are stored; the vectors are not redistributed. EPSG:5070 device-independent 2 km centers and GSHHG land classification passed the pre-mask threshold in all eight footprints (489 to 1,199 land centers). No weather-validity claim yet. The no-rainfall footprint receipt and the eight individual land-coordinate hashes matched in two isolated output directories with GDAL 3.10.3/PROJ 9.6.0. The test fixture covered all four polygon levels and a boundary tie. Nominal NHC anchors do not confer as-issued or operational claims.

Reproduce from this directory:

    python -m unittest -v test_inventory.py
    python -I -S inventory.py > fresh_inventory.json
    python -I -S shoreline.py fresh_mask > fresh_shoreline.json
    cmp shoreline_receipt.json fresh_shoreline.json
    /usr/bin/python3 footprint.py fresh_mask fresh_shoreline.json fresh_footprints > fresh_footprints.json
    cmp footprints.json fresh_footprints.json

Next gate: validate bounded range bytes and Stage IV CONUS members, sample their verified masks on the frozen land cells, apply the complete-case rule, and report per-family outcomes and the locked aggregate only if at least six remain.
