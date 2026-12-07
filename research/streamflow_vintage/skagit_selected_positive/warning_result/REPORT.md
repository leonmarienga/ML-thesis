# Skagit archived warning capture: two dated keys, incomplete product coverage

**Warning-side partial freeze only; stage gate remains closed.** The [fixed protocol](../PROTOCOL.md) was committed before retrieving event warnings or continuous stage. This is a selected positive control with publicly known crest context, not blind external validation. No USGS event stage, crossing, lead time, or original public receipt was assessed.

Of the 20 prespecified day/product ZIP requests, 12 initially passed. One retry each, using the identical eight failed URLs, recovered five. The final successful ZIPs cover **408 of 480 product-hours**: all ten FLSSEW days and seven FLWSEW days. FLWSEW remained unavailable for UTC days **16, 18 and 19 November**. Each last response was HTTP 503, not an empty archive or a confirmed absence of a warning. No accepted ZIP hit the count limit. Failure bodies, response headers, and retries are retained. Missing FLWSEW days can affect the completeness of the warning roster even if another product reports the same event.

Within the certified portions, both implementations identified 244 distinct office member identities (name and exact-byte hash), and **27 MVEW1 segments** with a matching office/time header, a single target H-VTEC line and a bound dated warning key. Event **0068** has six distinct member segments (13 Nov 01:12 through 14 Nov 06:42 UTC); event **0079** has 21 (14 Nov 20:49 through 20 Nov 03:14 UTC). The latter includes one correction. Both keys have year 2021, office KSEW, phenomenon FL and significance W. These are two archived event keys, not 27 events, not two hydrologically independent episodes, and not a complete set of issuances. Timestamps come from the preserved archive identity, corroborated by the WMO header, not dissemination timestamps. Dates beyond the main window are flanking archive context. Some ZIP entries share a filename; offsets and content hashes, not filenames alone, preserve identity.

## Boundary and next step

Recover the three **same** failed FLWSEW partitions and verify full warning coverage before requesting the stage archive. A different index may identify paperwork but cannot silently supply missing exact ZIP coverage. If coverage cannot be established, record the blocked join and retain this partial result; do not widen the window, treat failure as absence, or infer recipient time. Historical category and local gauge reference are separate gates. No funding labels, FY2025 outcomes, or Track A changes.

## Clean replay

Use this package from the study directory containing the pinned REQUEST_PLAN.tsv.

```sh
mkdir clean-warning
tar -xJf warning_result/IEM_EXACT.tar.xz -C clean-warning
sha256sum -c warning_result/SHA256SUMS
python -I -S -B warning_result/audit_iem.py clean-warning/captures | cmp - warning_result/WARNING_LEDGER.json
node warning_result/verify.cjs clean-warning/captures warning_result/WARNING_LEDGER.json | cmp - warning_result/CHECK.json
python -I -S -B warning_result/check_originals.py clean-warning/captures | cmp - warning_result/RETRIES.json
```

Python checked the original ZIP CRCs and partition identities. The independent Node verifier decoded each ZIP member by central-directory offset and independently bound VTEC lines. Duplicate-path concatenation was rejected as a verification strategy. The exact-byte bundle reproduces deterministically. Replacing one retained source byte was rejected by the hash check before a ledger could be emitted.
