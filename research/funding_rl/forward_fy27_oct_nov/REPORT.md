# Label-free FY2027 discovery roster: October–November 2026

The same restricted ten-field query used for the earlier July–September discovery frame returned **68 area records representing 13 major disaster declarations** from OpenFEMA. The declaration dates range from October 2 to November 26. The FEMA ArcGIS representation returned **zero** features under the same fiscal-year and date filter, with a July 30 HTTP Last-Modified header. That header is consistent with an older returned edition, but is not proof of product completeness, publication timing or the reason the response omitted the rows. **The strict agreement gate failed. None of the 13 declarations is admitted for funding validation.** The exact filter, dates and no-outcome rule were set locally before capture in the [protocol](PROTOCOL.md).

Eleven incident periods started before October 1; one latest recorded period has no end, and a different row ends after its own declaration date. Declaration year and month are not physical episode boundaries, and a current end date is not automatically valid as a decision-time feature. Against the exact prior July–September discovery roster, 27 complete dated interval pairs overlapped. Only one is assigned here: the [FEMA Northern Mariana Islands notice](https://www.govinfo.gov/content/pkg/FR-2026-09-29/html/2026-19857.htm) and the [SBA Guam notice](https://www.govinfo.gov/content/pkg/FR-2026-10-14/html/2026-20983.htm) both name Super Typhoon Bavi and July 4–12, 2026 for DR-4931-MP and DR-4946-GU, respectively. Keep them in one conservative purge group across FY2026 and FY2027. Dates or broad hazard labels alone do not resolve the other pairs; no independent-episode count is certified.

The computed first days after the maturity floor run from January 1 to February 25, 2030. They are not expected release dates and do not justify waiting to complete the thesis. All labels are unopened, all decision clocks unverified, and no original benchmark or review package changed.

## Reproduction

The two small raw projected responses, the exact earlier frame (Git blob `d1c95eee28fd492cf0f0bcd2921745af5416f2ad`), and sanitized clock fields are pinned. Acquisition queries are in `acquire.sh`; a later request may return a different administrative edition. The Federal Register documents are linked and digest-checked during the optional notice verification; complete notices were not mirrored. Neither document was used as a funding label.

```sh
sha256sum -c INPUTS.sha256
python -I -B analyze.py . | cmp - RESULTS.json
python -I -B verify.py . | cmp - VERIFY.txt
# After obtaining the exact linked notice HTMLs:
python -I -B verify.py . gu-notice.html mp-notices.html
```

The SQLite cross-check independently counted records, checked maturity days and rebuilt all interval pairs. The exact two notice documents were also checked for docket, agency and incident identity. No FY2025 outcomes, model fits or new forecasts.
