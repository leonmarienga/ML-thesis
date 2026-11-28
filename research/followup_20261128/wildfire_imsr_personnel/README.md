# Can recent wildfire staffing trends improve the next report's personnel estimate?

A fixed, damped one-day trend beat simple persistence in each of two retrospective IMSR seasons without fitting parameters. The outcome is **personnel reported as assigned to active incidents**, not needed personnel, actual delivery, wildfire severity, damage, humanitarian need, or FEMA funding.

| Target season, Aug–Oct | Eligible of 920 region-days | Persistence MAE | Damped trend MAE | Improvement |
|---|---:|---:|---:|---:|
| 2020 | 920 | 152.87 | 136.35 | 10.81% |
| 2021 | 790 | 102.75 | 95.25 | 7.30% |

Primary MAE averages regions equally within season. With seasons weighted equally, the difference was −12.01 personnel (challenger minus baseline). Descriptive pooled row MAE was 129.72 vs 117.36 over the same 1,710 cases. All 130 exclusions had at least one missing report key; no missing person count was replaced with zero. The improvement is not region-wide: only five of ten regions improved in each year (not necessarily the same five), and intra- and cross-region outcomes are correlated during the fire season. Two time blocks do not support a generalized inferential claim.

The pre-scoring gate was ≥5% improvement in each season. **Passed for advancement to a new validation study, not for adoption or thesis promotion.** This was reconstruction from date-labeled processed archives. It does not establish the input was publicly available at an operational prediction deadline or the results generalize to days with missing reports. The methods are not a learned model and do not estimate a causal staffing or logistics improvement. No model parameters, jurisdiction eligibility or forecast methods were revised after scoring. No FEMA data, reserved FY2025 outcomes or participants entered this work.

## Reproduce

The primary source is Nguyen, Belval, Wei, Short and Calkin's [version 3 IMSR dataset](https://doi.org/10.6084/m9.figshare.24243184.v3), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), extracted from NICC reports. See [methods and data dictionary](https://doi.org/10.1038/s41597-023-02876-8). The published findings here are new calculations using the authors' reported regional personnel counts, not a new version of the source data.

```bash
curl -fL 'https://ndownloader.figshare.com/files/42560809' -o resource_summary.csv
python -I -S pilot.py resource_summary.csv fresh
python -I -S verify.py resource_summary.csv fresh/result.json
cmp result.json fresh/result.json
cmp season-gacc.csv fresh/season-gacc.csv
sha256sum fresh/case-errors.csv
```

- The publisher's version endpoint identified 484,485 source bytes and MD5 `6d88f8ca0057d1fa64d443e7f65e31a2`. Exact input SHA-256 is checked by `pilot.py`. The wider archive, incident names and incident-level records were not downloaded or used. A separate GACC activity table was fetched for provenance only and was not consulted for scoring.
- Fresh isolated Python runs yielded byte-identical outputs. The independent SQLite date-join matched both eligible counts and seasonal metrics to relative tolerance 1e−13, including the same advancement decision. Case errors are generated locally rather than duplicated; their SHA-256 is `bcc8f25ace0553de41b1fb274a6e2da3a167faa3984a22336b492a36143293a7`.
- The locked, pre-scoring [protocol](PROTOCOL.md) SHA-256 is `10884e1aa88a58bdc6f4f3c7a59973a6b61696ac4fcd90f822122389346f7e58`.

Next, secure edition and observation provenance for a disjoint 2022–2024 cohort if public NICC coverage and field comparability permit, freeze the original rule unchanged, and score separately. Do not merge these dates into a funding validation set or retroactively select better-performing regions.
