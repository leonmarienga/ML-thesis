# Lower Skagit: selected positive-control archive audit

**Frozen before retrieving event-level archived bulletins or continuous stage values.** This is a deliberately selected, expected-positive mechanism check, not a blind holdout, forecast accuracy estimate, or count of independent warning successes. It follows the Nashville and Cedar Rapids archive methods in a different basin and warning office. The 28-ft level, fixed dates, source admission and abstention criteria are locked here. No FEMA obligations or need targets are involved.

## Site, forcing and selection disclosure

NASA's IMERG retrospective identifies two November 2021 atmospheric-river pulses and locates the second at 13–16 November near Vancouver and Seattle. The contemporaneous USGS regional alert identifies rain on snow and Skagit runoff as a plausible physical mechanism. This supports investigating the lower-basin outlet; it is not a site-specific rain total or a calibrated rainfall–stage relationship. NOAA and USGS pair forecast point MVEW1 with USGS 12200500, Skagit River near Mount Vernon, Washington; the USGS archive identifies NGVD 1929 as the local reference in its older annual record and its legacy station description. Do not substitute the upstream Concrete gauge (CONW1) or use an elevation conversion.

Screening also exposed public, outcome-bearing summaries (including the county's retrospective crest table and a research-center search excerpt). No exact continuous observation vector, event product, authored lead time or threshold-crossing bracket was downloaded or analyzed before this freeze. Public crest knowledge is disclosed; it is not an adjudication input or a blinded target. The published sources justify treating this as a selected positive control and **disqualify** its use as a new independent performance sample. The existing thesis checklist contained no Skagit, MVEW1 or 12200500 entry; this does not assert absence from unindexed work.

Historical Skagit County releases show a 28-ft Mount Vernon flood level in 2003/2004; this alone does not certify all 2021 criteria. Use exactly 28.0 ft of local gauge height as an analytical threshold. Obtain an in-window historical stage-category statement and verify same-site local-reference comparability before labeling a result operational. Do not reuse the separate county flood phases as NOAA categories. If certification remains incomplete, report only local-stage sampling relative to the analytic level; do not change threshold or window to induce a result.

## Exact inputs and phase order

Main analysis window: **[2021-11-13 00:00, 2021-11-19 00:00) UTC**. This covers the dated forcing and two calendar days after November 16 for lag. Flanking coverage uses **[2021-11-11 00:00, 2021-11-21 00:00) UTC**, not the main denominator. The plan fixes ten one-day UTC partitions per stream. Do not count successive pulses as separate independent outcomes.

1. **Bulletins first.** Request exact IEM FLWSEW and FLSSEW ZIPs with KSEW, daily half-open intervals and limit 100. Preserve exact bodies, headers, hashes and member names. Refuse invalid/truncated/capped coverage; only bisect a capped daily window into predetermined midnight–noon and noon–midnight halves, then abstain if still unresolved. Require matching origin/identifier and pair encoded P-VTEC and MVEW1 H-VTEC within the same segment; keep corrections and author/product clocks separate. Track warnings versus advisories by explicit phenomenon/significance and dated event key, not edition count. Freeze the archive roster with separate verification before obtaining stage. Preserve unmatched or ambiguous messages; do not guess. Empty archives are not proof of no issuance.
2. **Stage second.** Use only exact USGS-12200500 continuous local stage, parameter 00065 and instantaneous statistic 00011, in feet; retain approved and unqualified values, fail on conflicting timestamps or unresolved series/reference. Default OGC daily interval is closed; deduplicate identically repeated boundaries. Preserve native observations and separate exact half-hour grid (288 main positions). Keep quarter-hour and other off-grid counts apart, no imputation or interpolation, and distinguish sampled runs from continuous trajectories. For a half-hour rising crossing require adjacent on-grid below/at-or-above samples; a gap or already high at entry is left-censored. Record native sampling gaps and, separately, any adjacent native pair with separation no more than 30 minutes that brackets the level. If more than one qualifying rise is retained, report each without choosing by bulletin proximity. A stage response limit or admission failure produces a no-score receipt, not a substitute gauge.
3. **Join only the frozen sources.** Preserve truncation, unmatched and censoring reasons. A time difference is authored lead only for a traceable archived warning statement matched to an admissible crossing; bound it using both ends of the sampled bracket. Do not turn the authored clock into release, recipient exposure, protective action or measured effectiveness. A prose estimate is not a sampled observation and is not a forecast suitable for scoring without a frozen, comparable target/clock definition. No accuracy rate, funding performance, welfare or field-effect inference follows from one case.

## Rebuild the metadata-only freeze

```sh
sha256sum -c SHA256SUMS
python -I -S -B plan.py | cmp - REQUEST_PLAN.tsv
node verify.cjs REQUEST_PLAN.tsv | cmp - CHECK.json
```

See [sources and constraints](SOURCES.tsv). No held warning or stage requests were executed for this checkpoint.
