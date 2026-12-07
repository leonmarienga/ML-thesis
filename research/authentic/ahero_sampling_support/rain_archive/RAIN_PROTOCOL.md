# Ahero archive precipitation pilot: frozen retrospective scope

Admit only the locked D8 bridge-proxy support (13,833 native
pixels, SHA-256 of sorted interleaved global row/col pairs
4312f849631be3ce42a69594b2c5dc7e01c44c733ccbc743201ae3671861d287).
Physical estimand: catchment-area weighted depth, not discharge, inundation,
receipt or service. Dates chosen in view of the known selected flood episode,
not blind validation. Predeclare March 21–22, 2026 as date labels. Acquire
both date labels from CHIRPS3-GEFS nominal March 18/19 00 UTC archives, and
each corresponding final CHIRPS3 sat/rnl version. Four forecast and four
reference objects maximum in this version. Report all forecast-date pairs
or explicit missing statuses. Don't substitute a different issue date when
one fails. The March KMD CAP advisory is qualitative external context, not
a numerical rain label or proof that a CHIRPS file reached anyone.

Use product metadata to predefine matching daily conventions and mm per
date. The final references allocate a shared pentad through IMERG Late or
ERA5, and station observation clocks may vary. These are two dependent
daily proxy labels. If the forecast is a documented accumulation over UTC
days but the reference is nominally daily disaggregated, pair by labels
and explicitly distinguish from exact timing or an independent gauge truth.

Check upstream mask index digest before read. Test that the 0.05-degree
GeoTIFFs share the same WGS84 lattice over the mask, even if extents differ.
Compute ellipsoidal area for every occupied D8 cell and group the areas to
their containing raster cell by whole-cell footprint if native edges align
or exact axis-aligned rectangle intersections otherwise. No bilinear
interpolation or zero filling; valid only finite nonnegative values not
nodata. Require complete positive-weight coverage in both forecasts and
both final references for each matched day to publish paired differences;
show any partial area but leave paired score blank. Independently check
sum of support weights against locked footprint area; use the same fixed
weights everywhere. If lattice, CRS, units, dates or licensing can't be
verified, abstain from the affected comparison.

Report area-weighted mean depths for all objects, signed differences to
each proxy by issue/date, and two-day totals for fully admitted pairs.
No inferential score from one selected episode and no treatment of
sat/rnl as independent repeats. Preserve byte hashes, exact versions,
header provenance, failed requests and current versus historical clocks.
Do not claim original March availability of a July-modified CHIRPS3-GEFS
copy without separate dated evidence for that exact edition. July 2026 was
the provider's exclusive transition from CHIRPS2-GEFS; this establishes a
separate archive lead, not the availability of March CHIRPS3. Legacy v2
could be audited separately, not substituted into the predeclared tests.

Preflight only: UCSB final rnl/2026 index returned March 21/22 names with
November 9, 2026 copy time, 13.3/13.1 MiB. SAT index and legacy CHIRPS2-GEFS
root returned HTTP 429; no retry or bypass in this wake. Check provider
limits and required availability metadata on next wake before trying any
data. No bytes of a rainfall raster were fetched.

## Frozen object and acquisition rules

See OBJECTS.tsv. Final SAT names now confirmed by the UCSB index after
cooldown; server listing of both March dates is November 18, 16:38 with no
visible timezone. RNL and SAT exact object versions remain to be pinned at
download. Use one bounded fetch per key in a pass, sequentially. Keep each
status/header/hash and stop further requests at provider 429 (report all
unrequested keys explicitly). Follow any Retry-After before considering
the same authorized URL later. Check dimensions, CRS, transform, type,
metadata scale and nodata before reading the footprint. Provider-documented
mm/date semantics may support units when GeoTIFF has no unit text; do not
ignore any metadata conflict. Uniform density within each 0.05° cell is an
explicit weighting approximation, not measured sub-grid precipitation.
