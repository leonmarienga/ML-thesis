# Bridge-proxy D8 delineation (no precipitation opened)

This plan follows the confirmed vector displacement. Use native HydroSHEDS
v1 Africa 15-arc-second DIR and matched count ACC archives only. Require both
WGS84 north-up 1/240° grids with identical georeferencing, no resampling,
recognized content/hash and provider-consistent data codes. For a first crop
retain native cells in lon [34.65,36.10], lat [−0.75,0.55], rounding the window
out to source cell edges. If any routed mask touches this crop boundary or
its direct source-count comparison fails, rerun once with every bound widened
by 0.50°. If still incomplete, abstain. Do not tune after seeing rain.

The published selected polygon pour point (34.90625, −0.21875) must coincide
with the native center from the vector receipt and reach the immediate
downstream published pour cell (34.87708333333353, −0.260416666666629) by
DIR using ESRI D8 powers of 2. Do not redirect cycles, sinks or NODATA.
Anchor the bridge query at the ESIA bridge-vicinity proxy
34.920925 E, −0.172314 N. Candidate cells are valid inland DIR cells within
1.00 km spherical distance, which route to the vector anchor and have ACC
strictly greater than 0.5 times anchor ACC. Greater than half implements a
dominant-path criterion, not a target drainage area; require that all
admitted candidates lie on one single flow chain. Select the closest cell,
ties by row then column. Also report the same rule at the four ±0.001°
shifts and the nearest alternative along the same chain (don't promote
a different catchment if a coordinate lacks an admissible cell). If no
primary or multiple candidate chains, abstain from bridge-specific support.

For each retained outlet, reverse trace D8 and require exact mask cell
count against ACC (includes source cell), independent upstream closure,
and no mask pixel on crop edge. Report area in WGS84 via a latitude-aware
pixel-area computation, not simply count times a constant. Report mask
overlap and area range across sensitivity cells. Preserve the centers,
offsets, routing counts, software and digest. Even a passing mask is a
geospatial estimate anchored to the ESIA proxy, not a surveyed bridge
gage basin, stage series or passability result. No rainfall or weather
analysis before a separate fixed support/clock protocol.
