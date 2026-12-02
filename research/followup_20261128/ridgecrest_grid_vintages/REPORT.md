# Ridgecrest ShakeMap editions differ at the same fixed probes

We compared the **same US source and product code** at the archive-eligible +15-minute and +24-hour heads from the [prior version-clock screen](https://github.com/leonmarienga/ML-thesis/blob/430ae592ebb351b027992a2250cdad9c14b37634/research/followup_20261128/shakemap_vintages/REPORT.md). USGS preserved [v1](https://earthquake.usgs.gov/product/shakemap/ci38457511/us/1562383521738/download/info.json) and [v5](https://earthquake.usgs.gov/product/shakemap/ci38457511/us/1562426166559/download/info.json) with exact grid products. Their product update times are approximately 5.5 minutes and 11.94 hours after the retrospective catalog origin. Neither time certifies real-time receipt.

Both editions use the same unit headers (intensity and PGA in percent of gravitational acceleration, not g). Their printed lattice has nominal spacing about 0.0167 degrees, but the bounds changed and the grids contain 211,140 versus 367,037 nodes. Each of four geographic probes has a surrounding native rectangle in both editions. We computed independent bilinear interpolants, then repeated each comparison by taking the nearest native node. Neither method observes ground motion at those probes.

| Locked probe (lon, lat) | MMI v1 → v5 | MMI change | PGA v1 → v5 (%g) | PGA change (percentage points of g) |
| --- | ---: | ---: | ---: | ---: |
| −117.81, 35.79 | 7.82 → 7.60 | −0.22 | 34.49 → 30.28 | −4.20 |
| −117.67, 35.62 | 7.92 → 7.20 | −0.72 | 36.00 → 34.97 | −1.03 |
| −118.00, 35.00 | 4.60 → 3.70 | −0.90 | 4.99 → 3.97 | −1.02 |
| −118.24, 34.05 | 4.20 → 4.22 | +0.02 | 1.88 → 2.66 | +0.78 |

Units and methodology follow the [USGS product format](https://ghsc.code-pages.usgs.gov/esi/shakemap/docs2020/manual4_0/ug_products.html). The changes have the same signs under the nearest-node check. The last probe's MMI change is close to the source display resolution and should not be treated as operationally significant. These differences are not errors against truth or an area-wide trend. They concern four prespecified points in one earthquake and one product track.

The v1 metadata identifies a point source and reports zero seismic stations and intensity observations; v5 is non-point-source and reports 957 stations and 2,653 intensity observations. The two editions also differ in literal archived source-depth metadata (−0.9 and 17.0). These are provider metadata, not independently cleaned observations. Because edition, source representation, input mix and bounds change together, this contrast cannot identify the separate effect of any one change. Both are automatic model products, not independent instrument measurements or evidence of impact, funding or allocation. No protected FY2025 outcome was accessed.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python -I -B verify.py` for the compact ledger. Its 32 corner instances and exact rational estimates are pinned in `checks.json`. For full source reproduction download the exact `grid.xml` and `info.json` at each `url` in that receipt, name them `UPDATESTAMP-grid.xml` and `UPDATESTAMP-info.json`, then run `python -I -B compare.py NATIVE_DIRECTORY > rebuilt.json` and `python -I -B verify.py NATIVE_DIRECTORY`. Both reductions matched byte for byte. A separate Decimal verifier recalculated the estimates with sequential interpolation and found all saved corner values directly in native XML text. Raw grid files remain source-linked, not embedded in the review bundle. The protocol was locked at 08:12:09 UTC before requesting any values; the thesis review ZIP is unchanged.
