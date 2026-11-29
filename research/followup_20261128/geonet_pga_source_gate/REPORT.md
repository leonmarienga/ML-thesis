# GeoNet strong-motion acquisition gate

**RQ2 disposition: source acquired for two discovery fixtures; no transfer fit or validation.** The earlier [USGS ground-motion experiment](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/research/continuous/earthquake/REPORT.md) used a geometric mean of two valid horizontal components with explicit quality screening, site velocity and rupture-derived Joyner–Boore distance. It did not establish a reliable physics-informed improvement. This audit checks a different data provider and region, not another fit on the prior USGS events.

Two event IDs were used as source fixtures, not a validation cohort: the GeoNet API documentation's M5.4 St Arnaud example, and the M7.8 Kaikōura event documented by GeoNet. Each [processed strong-motion response](https://api.geonet.org.nz/#strong) was matched by exact event ID to the provider's [quake catalogue](https://api.geonet.org.nz/). The two catalogue origins had no candidate within two minutes in the 28-row prior USGS source manifest. This is a bounded overlap screen, not evidence of independent instruments across provider archives or a statement that other datasets never used these events.

| Fixture | Catalogue origin (UTC) | Event-station-location rows | Positive reported horizontal PGA | Maximum reported horizontal PGA |
| --- | --- | ---: | ---: | ---: |
| Kaikōura, 2016p858000 | 2016-11-13 11:02:56.346 | 217 | 217 | 127.5003 %g = 1.2750 g |
| St Arnaud, 2020p666015 | 2020-09-03 10:13:00.607 | 217 | 216 | 2.3055 %g = 0.02305 g |

The St Arnaud row at THOB has no horizontal PGA; zero is not substituted. The responses share 171 network-stations but 157 network-station-locations. The repeated sensors and within-event dependence preclude counting the 434 rows as independent events. The PGA figures are the greatest returned summary values, not an impact proxy, and no event or site was chosen by its returned magnitude of shaking.

## Why the transfer gate stays closed

- The [API specification](https://api.geonet.org.nz/) supplies percent-g units but not a documented match between this processed endpoint's horizontal statistic and the prior geometric-mean endpoint. GeoNet's [Shaking Layers technical guidance](https://static.geonet.org.nz/info/resources/applications_data/earthquake/shakinglayers/shakinglayers_guidelines.pdf) (§2.5.1) describes a maximum-component default for that related product. Do not transfer that definition to the processed endpoint without component-level confirmation, and do not use a modeled grid as an independent observation.
- Neither response exposes Vs30, a named Rjb/Rrup field or the prior channel-level quality evidence. The generic distance field is not a substitute for Rjb. The processing version identifier and the earthquake origin timestamp are not first-publication or decision-maker receipt timestamps.
- The [GeoNet volume product documentation](https://www.geonet.org.nz/data/types/strong_motion) and [2023 NZGMDB data descriptor](https://doi.org/10.1785/0120230184) describe component-level or quality-controlled alternatives and site/source/path metadata. Before fitting, acquire a versioned, joinable component extract; align the horizontal definition, site domain and mechanism; screen for overlapping sequences and shared model-development events; then register a cohort and physics-only, real-only and hybrid comparators before examining its held targets. A catalogue with many sensor rows is not a substitute for enough independent and comparable earthquakes.

## Reproduce

Use the filenames and SHA-256 values in `checks.out`. The four public responses were downloaded and byte-pinned in the working archive, but not mirrored into the thesis repo. A live reretrieval may produce a different revision; do not silently substitute it. Download `https://api.geonet.org.nz/intensity/strong/processed/<event-id>` to `<event-id>.json`, and `https://api.geonet.org.nz/quake/<event-id>` to `<event-id>.event`. Extract `research/continuous/earthquake/inputs/earthquake_sources.csv` from frozen commit `b0b6edb229d112dd6d11896a512bf1112414e4f6` to `usgs_manifest.csv`. Compare the regenerated output with the pinned audit, which includes byte hashes:
 
```sh
python audit.py /path/to/the/five/inputs | cmp - checks.out
```

No adaptation, forecast performance, loss estimate, administrative obligation or operational claim is made. No reserved FY2025 outcome was accessed, and the fixed thesis manuscript and review package are unchanged.
