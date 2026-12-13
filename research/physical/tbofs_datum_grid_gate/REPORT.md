# Tampa Bay datum and grid reconciliation for four archived forecasts

Recovered the [NOAA model grid and datum files](https://noaa-nos-ofs-pds.s3.amazonaws.com/index.html#OFS_Grid_Datum/) and reconciled all four [Eta and Idalia station headers](https://github.com/leonmarienga/ML-thesis/blob/6ba3d9496f17748967571a71ca7cde1445e6e201/research/physical/tbofs_station_archive_gate/REPORT.md) to their coordinates. This resolves the coordinate-index convention in those files. It does **not** yet justify converting forecast heights or admitting these records to a decision-time skill comparison.

## What the exact files established

- The 290 × 176 longitude/latitude arrays in the model grid and datum file agree within 5.7 × 10⁻¹⁴ degrees per axis. The two downloadable object copies are pinned by byte size and SHA-256. The datum file's creation attribute reads 23 August 2010; its archive copy reports a November 2023 modification. Neither timestamp identifies which exact file was used for historical operational displays.
- Treating the station files' `Ipos/Jpos` as **zero-based** and bilinearly interpolating the grid coordinates reproduces **284/284** station pairs to within 1 × 10⁻⁹ degrees; treating them as one-based matches **0/284**. Four positions per file are fractional, so rounding blindly is not the same convention. Row 0 changes from (130,256) in the 2020 cycles to (120,262) in 2023. The same station-file name and array index do not guarantee a stable point.
- The offshore point nearest St. Petersburg is row 11, at grid (51,149), about 396 m from the current gauge location. At that wet cell the datum file contains `mllwtomsl = −0.3678 m`, `mhhwtomsl = +0.3227 m`, and `navd88tomsl = +0.0921 m`. The [2018 gauge benchmark sheet](https://tidesandcurrents.noaa.gov/benchmarks/8726520.html) places local MSL at +0.366 m above MLLW in the 1983–2001 tidal epoch. The absolute grid offset magnitude is close (1.8 mm apart), but this is not proof of the operational extraction method between gauge and model point or of historical model vertical zero.
- **Sign gate:** the [OFS FAQ](https://tidesandcurrents.noaa.gov/ofs/ofs_faq.html) gives a CBOFS display example that adds `mllwtomsl` to `zeta`. The downloaded TBOFS field's attribute describes MLLW minus MSL and is negative at this point. If the modeled zero were MSL, adding and subtracting the stored field would yield −0.3678 and +0.3678 m respectively for a zero reading, a **0.7356 m** difference. The gauge datum supplies a sign check for a hypothetical MSL reference, not proof that either formula reproduces historical TBOFS displays. Require a matched archived display/value or a version-specific operational conversion source before any correction or scoring.

The [official NOAA AWS archive instructions](https://github.com/NOAA-Big-Data-Program/nodd-data-docs/blob/main/OFS/README.md) and NOAA's [September 2024 version notice](https://tidesandcurrents.noaa.gov/ofs/publications/scn24-77_nos_sscofs.pdf) provide a second bounded Helene archive probe. The four September 26 station prefixes under the monthly directory and the alternative date-directory prefix returned empty key lists. This corroborates the scoped catalog gap, not model non-operation, absence from every archive or evidence about water conditions.

## Reproduce

```sh
sha256sum -c SHA256SUMS
python -I -B -S verify.py | cmp CHECK.txt -
# Optional acquisition: raw provider objects are not duplicated in Git.
python -I -B -S acquire.py > acquisition-replay.json
# PARENT contains pinned OBJECTS.json and the four exact historical files.
python -I -B -S datum_check.py "$PARENT" | cmp DATUM_CHECK.json -
```

The audit uses standard-library HTTP and system libnetcdf.so.22. Two exact replays matched. A separate arithmetic check tests coordinates and the sign diagnostic. The comparison reads coordinate, wet-mask and datum fields, never modeled or observed water levels. It supplies neither historical availability times nor outcome evidence, funding labels, calibration or operational guidance. Frozen Track A, FY2025 outcomes, and the supervisor-review package remain unchanged.
