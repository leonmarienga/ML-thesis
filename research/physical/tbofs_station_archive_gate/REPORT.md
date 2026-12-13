# Tampa Bay coastal forecast intake: stored forecasts without a verified release clock

**Disposition:** recovered four NOAA Tampa Bay Operational Forecast System (TBOFS) station-forecast files for Eta (2020) and Idalia (2023). The archive can support retrospective metadata checks. It does not yet verify the historical station mapping, vertical reference or first-publication time needed for a decision-time forecast comparison. No modeled or observed water-level values were read or scored.

The [NCEI TBOFS catalog](https://www.ncei.noaa.gov/thredds/catalog/model-tbofs-files/catalog.html) provided the 00 and 12 UTC cycles on **11 November 2020** and **29 August 2023**, in the documented [Eta](https://www.nhc.noaa.gov/data/tcr/AL292020_Eta.pdf) and [Idalia](https://tidesandcurrents.noaa.gov/news_posts/article.html?post=1810) storm windows. This is a discovery audit of two episodes, not four independent storms or an unexamined skill sample. Each downloaded object has a recorded catalog path, size, SHA-256 and HTTP and catalog modification time. [NOAA's OFS FAQ](https://tidesandcurrents.noaa.gov/ofs/ofs_faq.html) distinguishes nominal cycle and posting and documents filename changes.

- **Measured archive time coordinates:** the first time equals the cycle and the last is +48 hours, with 481 values spaced six minutes apart. Interpret the internal model times as UTC using the provider documentation. The ROMS history strings identify v3.7 for Eta and v4.1 for Idalia. Their creation-like clock readings are neither timezone-explicit nor dissemination records. All four archive copies have February 8, 2024 modification timestamps. Neither those timestamps, the first valid time, nor today's routine posting schedule proves original public release or decision-maker receipt.
- **Changed coordinate at the same model index:** both cycles agree within each storm date, and each has 71 model points. Seventy coordinate pairs agree across the two dates, but index 0 moved about **1.69 km**. The same array index and dimension alone are insufficient to join station series. The nearest model point to the present [CO-OPS St. Petersburg gauge 8726520](https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8726520.json) is index 11 in all four files, about **396 m** away. That proximity is not an authenticated extraction mapping or proof of the gauge epoch. The archived `zeta` is described as free-surface in meters but has no datum attribute. The gauge [datum and benchmarks](https://tidesandcurrents.noaa.gov/datums.html?id=8726520) do not prove the model's vertical zero. Water elevation, tide residual and inundation above ground are different quantities.
- **Helene gap:** the [consulted NCEI September 2024 catalog](https://www.ncei.noaa.gov/thredds/catalog/model-tbofs-files/2024/09/catalog.xml) lists no object dated **26 September** in the [Helene window](https://www.nhc.noaa.gov/data/tcr/AL092024_Helene.pdf), with either filename convention, although it lists some later September dates. This does not prove a failed operational run or an absence from all archives. No later cycle was used to backfill it.

## Reproduce

```sh
sha256sum -c SHA256SUMS
python -I -B -S verify.py | cmp CHECK.txt -
# Optional: retrieve the four files from the currently served catalog;
# preserve the original evidence if archive listings or copies have changed.
python probe.py > probe-replay.json
python -B -I -S inspect_nc.py | cmp HEADERS.json -
```

The header reader uses system libnetcdf.so.22, verifies each raw object's SHA-256 against OBJECTS.json, and accesses only headers, time and coordinates. Raw NetCDF files remain at the provider. Two header extractions matched, and a separate check recomputed cycle boundaries, the coordinate change and the approximate gauge offset. Before scoring, recover the historical mapping and datum, get version-specific release evidence, and predeclare an independent episode roster and tide-only and persistence controls with a verified usable clock. No FY2025 outcomes or funding validation, no new forecast skill estimate, and no change to frozen or supervisor-review artifacts.
