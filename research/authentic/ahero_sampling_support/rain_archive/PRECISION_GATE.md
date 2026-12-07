# Metadata-only affine rounding gate, before any rainfall pixel read

The first forecast header encodes 0.050000000745058°, the float32
representation of nominal 0.05°, from origin −180°, 60°. Require each raster
to be on the declared nominal 0.05° EPSG:4326 lattice up to the stored
metadata precision. For every product, check its origin relative to the
baseline lattice and its two opposing raster edges, each within 0.00001°
of the corresponding nominal edge; enforce resolution within 0.00000001°
and reject rotations. The edge tolerance is about one meter and is not a
physical geolocation validation. Canonically index on the exact nominal
lattice without resampling. Independently compute exact rectangle weights
over the stored affine geometry as a numerical sensitivity; publish both
means and the difference. If either positive-area support is incomplete,
leave the main and comparison means unscored and retain coverage. No raster
rainfall values had been read before defining this amendment.
