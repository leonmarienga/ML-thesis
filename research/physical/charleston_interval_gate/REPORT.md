# Charleston: archive product names do not identify peak support

At NOAA station 8665530, the verified hourly product matched the verified six-minute value at every common unflagged hour in the two fixed storm windows: **96 of 96** reported heights. The observations have the same station, GMT request and metric MHHW datum. These data are consistent with on-hour sampling of the six-minute product in the examined windows; they do not establish how every station, era or data product is constructed. NOAA's [API documentation](https://api.tidesandcurrents.noaa.gov/api/prod/) and [response help](https://api.tidesandcurrents.noaa.gov/api/prod/responseHelp.html) specify the products and flags.

| Named storm; fixed UTC window | Six-minute and hourly rows | Peak comparison |
| --- | --- | --- |
| Hurricane Idalia; Aug 30–31, 2023 | 480 and 48, all unflagged | Six-minute 1.056 m at Aug 31 00:18; hourly 1.037 m at 00:00. Difference 0.019 m. |
| Hurricane Matthew; Oct 8–9, 2016 | 480 and 48; 10 six-minute rows inferred, all off-hour | Withheld under the fixed complete-unflagged rule. The 48 common hours still agree exactly. |

The Idalia sensitivity over the ten possible six-minute offsets of an hourly read yielded maxima from **0.982 to 1.056 m**. The 0.074 m span is conditional on this observed series and the fixed window; it does not estimate a frequency, uncertainty interval, storm forecast error, or difference from an unobserved continuous peak. For Matthew, the first verified-water-level flag indicates an inferred value, so `q=v` alone does not establish entirely measured support. NOAA's [inundation history](https://tidesandcurrents.noaa.gov/inundationdb/inundation.html?id=8665530) identifies the named episodes. These are heights relative to MHHW, not storm surge residual, inland inundation, or evidence that the observations were available to an operator at their timestamps.

This is an authentic observation-support example, not a validation of the earlier fictional SWMM runoff rates. It supports carrying interval, timestamp grid and quality flags through the thesis data contract. The two events at a common station provide a local comparison, not independent validation of a predictive method. No new funding or participant data.

## Reproduction

The [protocol](PROTOCOL.md) was written before API retrieval at 21:15 UTC. SHA-256 of that plan: `844018638006f7136451a3e2f58780eb0abf063fe4a0c7138426f79e4ddb8eba`. All four requests listed in SOURCES.tsv returned HTTP 200. Preserve the original NOAA responses for exact historical replay, rather than assuming the current API will always return identical bytes. All times in RESULTS.json are UTC.

```sh
sha256sum -c INPUTS.sha256
python -I -B reconcile.py . | cmp - RESULTS.json
node verify.cjs . | cmp - VERIFY.txt
```

The independent verifier joins UTC epoch minutes and uses integer millimeters to confirm all 1,056 timestamps, 96 shared heights, the ten inferred six-minute rows, and both products' maxima and phase extrema for the sole admitted event.
