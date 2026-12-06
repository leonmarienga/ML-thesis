# Nashville held quarter: no sampled 40-foot crossing, one advisory episode

**Authentic fixed-calendar negative control, not a warning-skill estimate.** We fixed January–March 2022 before retrieving the records and froze the [independent warning-side extraction](../REPORT.md) before requesting the [USGS continuous series](https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous) for site 03431500. It is the same gauge as the excluded March 2021 positive discovery fixture, not independent geography.

All 14 USGS partitions returned below their caps. Of 4,501 returned rows, 12 were exact duplicate rows at shared request boundaries. The remaining 4,489 were approved, unqualified local gage-height observations in feet on the exact half-hour grid, all from the same series and no off-grid samples. The primary quarter has **4,298 of 4,320 slots (99.49%)** and 22 missing slots across 19 runs. The longest missing run spans three half-hour slots. Padding adds two other missing slots. No values were imputed. The highest sampled level was **34.60 ft at 23:30 UTC on February 24**. No approved sample met the fixed 40.0-ft level, including padding. Do not infer complete absence of sub-cadence or in-gap exceedance from sampled observations.

The IEM record contains one advisory event (ten versions), no matching flood warning in the captured products, and no numerical onset/crest/end dates in the Nashville H-VTEC strings. The prose is distinct: nine editions explicitly state the 40.0-ft flood level, corroborating the analytical level for this event, and some offer numerical stage projections. **This audit did not evaluate those projections.** As a secondary provenance check, all ten *reported observations* in the advisories match the later approved archive values at their stated CST sample minutes after conversion to UTC and rounding to the printed tenth of a foot. This is one source-alignment episode, not ten independent validations. Sample-to-authored offsets are not publication or recipient lead. The archive has a one-slot gap during the advisory period (February 24 at 04:00 UTC).

No measured threshold-crossing sensitivity can be estimated in this quarter. The advisory does not assert a flood warning was issued, and an advisory without a 40-ft crossing is not a warning false alarm. This site-quarter cannot establish warning specificity, advisory usefulness, first public receipt, field delivery or causal effectiveness. No cross-gauge/datum translation, funding inference or model promotion was made.

## Reproduction

[Exact primary responses](USGS_EXACT.tar.xz) and [request hashes](STAGE_REQUESTS.json) are retained. [Primary result](STAGE_RESULT.json), [independent Node check](INDEPENDENT_CHECK.json) and [secondary observation crosswalk](ADVISORY_TEXT_CHECK.json) are versioned separately. From the parent directory:

```sh
mkdir clean-captures
tar -xJf stage_result/USGS_EXACT.tar.xz -C clean-captures
python -B -S stage_audit.py clean-captures stage_result/STAGE_REQUESTS.json STAGE_GRID.tsv | cmp - stage_result/STAGE_RESULT.json
node verify_stage.cjs clean-captures stage_result/STAGE_REQUESTS.json stage_result/STAGE_RESULT.json | cmp - stage_result/INDEPENDENT_CHECK.json
python -B -I -S advisory_text.py STAGE_GRID.tsv NAST1_MEMBERS.zip | cmp - stage_result/ADVISORY_TEXT_CHECK.json
sha256sum STAGE_GRID.tsv
```

Use the expected grid hash in [ARTIFACT_SHA256SUMS](ARTIFACT_SHA256SUMS). Two exact compressed archive builds matched; a clean extraction regenerated the exact grid and both numerical receipts. A one-byte change to one observation response was refused. Fictional unit checks covered 95 and 96 below-level slots and a missing observation. Track A and the 143 reserved FY2025 outcomes remain untouched. No change to the sealed review edition.
