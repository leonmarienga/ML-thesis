# Frozen outcome-blind HydroBASINS geography check

Version 1; no rainfall values viewed. Use the provider's individual African
standard HydroBASINS v1c level-12 ZIP, not a rainfall raster. Record bytes,
hash, layer CRS and filter path. Bridge point: JICA/NIA ESIA printed GPS
site 34.920925 E, −0.172314 N, assumed WGS84 for mapping only. Ogira roster
point 34.9600 E, −0.1250 N; older table hypothesis 35+0.061/60 E,
−7.511/60 N only if read as decimal minutes. Neither validates 1GD02
station coordinates, and do not optimize over these point versions.

At each coordinate require point-in-polygon in the native level-12 layer.
If exactly one polygon contains it, record that ID; if zero or multiple,
abstain rather than select the nearest polygon. Record containment sensitivity
to four named ±0.001° east/west/north/south shifts (not field error bounds).
Follow provider NEXT_DOWN to terminal or flagged endorheic status; resolve
all reverse-reachable contributing polygons, excluding virtual edges out of
Endo=2 (provider UP_AREA excludes virtual links). Record published upstream area
and explicit summed sub-basin areas, with a 1% or 1 km² tolerance (whichever
larger) for the agency's rounded fields; if they disagree flag the discrepancy.
Check whether the Ogira routes enter the bridge polygon or are co-located,
divergent or downstream. GeoJSON only from an official protected source,
linked to original archive SHA; publishing subject to stated product license.
Do not interpret a containing-polygon pour point or area as the bridge itself.
Whether this passes or fails, bridge-level rainfall requires an explicit
proxy scope or an independently locked D8 snapped outlet and common grid.
No precipitation, flows, human outcomes, dispatch or passability measured here.

Ancillary pour-point check (added after polygon scan; no rainfall read):
retrieve only the official level-12 pour-point ZIP. Join by the frozen
polygon ID, not nearest point, check that it is unique for the selected
inland polygon, and report spherical point-to-point offsets to all three
references. Grid resolution is not a gauge error bound. Also join the
immediately downstream polygon to verify orientation; no river-distance
claim from the spherical offsets.
