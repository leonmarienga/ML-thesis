# Cedar Rapids: completed warning-archive intake, zero returned flood-product members

Completed the [frozen Cedar Rapids protocol](../PROTOCOL.md) on the warning side before requesting any stage observations. Exact IEM retrieval for FLWDVN and FLSDVN, center KDVN, supplied 28 successful uncapped weekly ZIP responses across the fixed quarter and its two-day pads. The 28 windows cover all **4,512 planned product-hours** with no unresolved request interval. Every returned ZIP is empty (identical 22-byte digest); there were no office flood-product member identities at all, not just no CIDI4 matches. Consequently there is no historical text threshold corroboration, event year, or author-time match in these captures.

Two integrity checks address query interpretation, not archive completeness:

1. In the [out-of-period IEM dated index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?by=pil&day=20&month=09&pil=FLW&year=2026), the named FLWDVN 01:50 edition appears. The same center/product ZIP route for that UTC day returns 11 exact members and the named edition's KDVN heading and PIL. This verifies a working route for that product and date, not that all earlier products are available or timely.
2. The [in-window March 15 office index](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?source=KDVN&year=2022&month=03&day=15) independently confirms that its HTML path serves dated content for KDVN: 179 distinct archived office product IDs, including regular and river products, but no FLWDVN/FLSDVN IDs on that date. This is a different endpoint of the same archive, not a second archive or route check for every day.

**Interpretation:** the captured products have zero members; this does not establish that the provider issued nothing or that no user received a bulletin. It is not a count of actual floods, missed warnings, or false alarms. The [metadata note](../DATUM_SOURCES.md) separates legacy NGVD29 gauge-zero metadata from station altitude in NAVD88. Neither source alone proves the historically applicable threshold or datum. Continue with the original analytic 12-ft level, never fill missing stage samples or convert elevations, and abstain from any historical category or skill claim without supporting evidence. No observations, funding outcomes or FY2025 holdout were opened here.

## Reproduce

The [exact response archive](IEM_EXACT.tar.xz) contains source bodies, URLs and headers, including both control responses. Two compressed builds matched byte-for-byte. From the study directory, with Python, GNU tar and xz:

```sh
mkdir clean-archive
tar -xJf warning_result/IEM_EXACT.tar.xz -C clean-archive
python -B -I -S certify_iem.py clean-archive/iem_captures REQUEST_PLAN.tsv warning_result/QUERIES.jsonl CIDI4-rebuilt.zip | cmp - warning_result/WARNING_CHECK.json
cmp CIDI4-rebuilt.zip warning_result/CIDI4_MEMBERS.zip
python -B -I -S verify_controls.py clean-archive/controls | cmp - warning_result/CONTROL_CHECK.json
python -B -S test_certify.py
```

Clean extraction regenerated both receipts and the exact selected-member ZIP. One added byte in a raw response was rejected. Six fictional parser checks passed separately; they do not stand in for observed products.
