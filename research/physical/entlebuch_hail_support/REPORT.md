# Entlebuch hail: a contemporaneous physical case, but unequal observation support

[Lainer et al. (2024), §§2–3](https://amt.copernicus.org/articles/17/2539/2024/) and the [versioned ground-data deposit](https://zenodo.org/records/10609730) describe the same 20 June 2021 Swiss storm. This provides an alternative case for a measurement-support audit after the U.S. catalog and SHAVE were found not to overlap. It does not join the U.S. hail product or verify it. The Swiss radar product is **MESHS**, not U.S. **MESH**. The authors already compared these sources; the arithmetic below is new checking of published quantities, not a new independent storm evaluation.

| Basis | Published size, mm | ≥20 mm | ≥30 mm | ≥50 mm |
| --- | ---: | ---: | ---: | ---: |
| HS2 impact sensor estimate, 770 m northeast | 14 | no | no | no |
| Drone after passage, largest detected hailstone | 39 | yes | yes | no |
| Author-estimated original size after melting adjustment | 44 | yes | yes | no |
| Radar estimated maximum around the survey location | 63 | yes | yes | yes |

The published drone count, 18,207 over 750.4 m², gives 24.263 detections per m², compared with 9 / 0.2 = 45 impacts per m² at HS2. This does not establish a sensor bias: HS2 saw about 3 min of impact, versus approximately 9.5 min of hail near the field, and is at another location. The drone footprint area is equivalent to 0.07504% of a 1 km² cell; that ratio is not proof of actual cell containment or representativeness. The published closest sensor, HS1 at 300 m, recorded no impacts despite the storm; it cannot be used as a verified no-hail label for the field or kilometer cell.

The paper's within-field virtual-placement analysis reported 34 of 10,000 virtual sensors exceeding 30 mm and 988 exceeding 20 mm, or 0.34% and 9.88% respectively. These are nested single-field resamples, not independent storms or general sensor sensitivity estimates. The 63 vs 39 mm contrast is a descriptive 24 mm difference between unlike supports, not a radar error estimate; the 44 mm adjusted value is an inference, not a measurement. The deposit's example NetCDF header shows n=18,212 while the paper analyzes 18,207; preserve both identifiers and verify screening before comparing archive rows. The reader could not load the precise 4.5 kB sensor object: native bytes/hash and rows were not verified. Do not substitute the catalog hash for a verified download.

**Future gate:** pin published file versions and native units, validate observation uptime before interpreting non-detections, freeze temporal/spatial matching and the source version, then retain independent storms and prespecified thresholds. A Swiss case is useful for physical method design but neither a U.S. storm test nor evidence of disaster obligations, losses, or relief effects. No participant data, FEMA records, FY2025 outcome access or archive change.
