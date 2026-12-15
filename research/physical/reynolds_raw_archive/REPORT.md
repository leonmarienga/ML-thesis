# Reynolds Creek RQ2: exact archive and header admission

The [USDA discharge listing](https://catalog.data.gov/dataset/reynolds-creek-experimental-watershed-idaho-discharge) identifies [streamflow.zip](https://ndownloader.figshare.com/files/44527871); the [precipitation listing](https://catalog.data.gov/dataset/reynolds-creek-experimental-watershed-idaho-precipitation) identifies [precipitation_0.zip](https://ndownloader.figshare.com/files/44527874). Both exact linked ZIPs were downloaded and inspected in December 2026. The discharge source is not the separate sediment listing. The old catalog route failed in the cloud browser but the current catalogue exposed the same discharge file ID. Catalogue pages show public access and CC BY 4.0; retain USDA attribution and source conditions. No archive is republished here.

| Archive | Bytes | SHA-256 |
|---|---:|---|
| Discharge | 15,805,897 | f20861bbf66fa5f4fe10618e4416ee656e72ab343c3c5c89393616811a1532e4 |
| Precipitation | 11,968,737 | 4f411d55f8a1e1fa1cc682159105fd2a9e31450bd1185786756e8a86ffcf5eaf |

Provider README and station headers identify version 1.00 (7 November 2001). Headers specify fixed Mountain Standard Time: add seven hours for UTC, without daylight rules. Outlet 166x76 has breakpoint and hourly discharge in m³/s (declared 1963-01-01 to 1996-10-01). The nearest precipitation header explicitly distinguishes unshielded, shielded and computed precipitation depth (mm); a dot marks missing values, not zero. These labels alone do not resolve all integration, accumulation, missingness or observation-availability rules. The [source methods paper](https://www.ars.usda.gov/ARSUserFiles/20520000/documents/wrr_discharge_sediment.pdf) describes hourly discharge derived from breakpoint discharge; do not count it as separately observed flow.

| Nearest among 53 archived breakpoint precipitation headers | Outlet planar distance | Declared period |
|---|---:|---|
| 166x94 | 270.083 m | 1968-01-01 to 1975-12-31 |
| 176x07 | 390.295 m | 1962-01-06 to 1996-10-01 |
| 176x14 | 627.823 m | 1968-01-01 to 1996-10-01 |

Distances use header coordinate differences within UTM zone 11, not verified watershed membership. They are a deterministic metadata shortlist, not a retrospective choice based on runoff. None is yet verified to represent the basin or distinguish liquid rainfall from snowfall/snowmelt. Nominal index coverage does not imply gap-free data. Historical decision-time publication/receipt is unverified.

Reproduce with `python verify_headers.py /path/to/archives`; compare with `verified_headers.json`. The verifier checks exact sizes/hashes, two README stamps, exact nested file names and selected normalized header hashes. Standard and optimized Python outputs matched; replacing rainfall with a same-size zero file was rejected. No precipitation or discharge values were parsed, scored, or used for fitting, and no FEMA material was accessed. Next: qualify gauges against a provider basin polygon and phase evidence before locking a retrospective development window; if these gates do not pass, do not promote this source to rainfall-only validation.
