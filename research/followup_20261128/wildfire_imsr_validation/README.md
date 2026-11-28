# Wildfire staffing: independent-season validation of a frozen rule

On the paired, scorable report dates, the same damped trend that passed the 2020–2021 discovery gate also cleared the unchanged 5% seasonal threshold in both chronologically later retrospective seasons.

| Aug–Oct target season | Scored of 920 region-days | Persistence MAE | Damped trend MAE | Equal-region improvement | Regions improved |
|---|---:|---:|---:|---:|---:|
| 2022 | 550 | 107.16 | 97.40 | 9.11% | 6/10 |
| 2024 | 920 | 131.79 | 114.51 | 13.11% | 9/10 |

The equally weighted seasonal gap is −13.52 personnel (challenger minus persistence); pooled case MAE is 122.57 vs 108.11. The result transports to the **observed, parser-valid days**, not necessarily to the whole 2022 season. Do not drop any geography: Northern California and Northwest were strong contributors in 2022, and Southern California and Northwest in 2024; Southern Area was worse by 27.84 personnel in 2022. There are two time blocks, not 1,470 independent experiments. No thresholds or predictions were fitted to these seasons.

## Coverage and evidence limitations

Of the [188 planned daily accession dates](../wildfire_imsr_independent/PROTOCOL.md), 183 exact publisher-linked PDFs downloaded. Five 2022 October dates have no link in the captured [NICC listing](https://www.nifc.gov/nicc/incident-information/imsr?page=2). The freeze used the first-page parser calibrated on non-test PDFs. It admitted 70/94 report days in 2022 and 94/94 in 2024. There were 14 first-page table exclusions in 2022; a separate diagnosis located the named table on page 2 in each, but those dates were **not recovered retroactively**. Another five 2022 dates failed the national sum test. A separate raw reading found the printed national totals differed from the sum of the listed regions by −7, +3, +1, +1, +1 on Sep 1, Sep 29, Oct 24–26, respectively (national minus regional sum). No mismatch was repaired or interpreted as known real coverage. All three consecutive dates must pass, so these gaps give only 55 paired 2022 target dates. The missingness is concentrated by period and likely not random. Five of six fixed-date secondary Poppler extraction checks agreed, with the remaining fixed date (2022-08-15) excluded because its table was not on page 1. All admitted reports nominally print 0730 MDT; these clocks do not establish historical release or when the underlying resource state was measured.

The estimand is next day's **reported assigned personnel in NICC's active-incident resource summary**, not staffing demand, welfare, actual shipment, economic loss, disaster severity or FEMA obligations. This is prospective-relevant methodology but retrospective evaluation. No exact public-vintage evidence, FY2025 outcome, human participant, or actual decision is part of the comparison. No claim of deployed skill or causal logistics benefit, and the frozen supervisor review package is unchanged. A distinctly labeled page-location sensitivity can measure the 2022 coverage bias after this checkpoint, without rebranding those examined seasons as independent again; mismatched national totals must remain quarantined unless independently reconciled.

## Replay

The [protocol and index screen](../wildfire_imsr_independent/) precede this analysis. The source ledger pins exact public edition URL/bytes and report-time fields; the numeric panel is a reduction of the publisher's reported regional Total Personnel field. Read and independently verify it without fresh downloads:

```bash
gzip -dc personnel.csv.gz > personnel.csv
gzip -dc index-dates.csv.gz > index-dates.csv
gzip -dc source-ledger.jsonl.gz > source-ledger.jsonl
python -B validate.py ../wildfire_imsr_personnel/pilot.py personnel.csv replay
python -B check_scores.py personnel.csv replay/result.json
cmp result.json replay/result.json
cmp season-gacc.csv replay/season-gacc.csv
```

To verify the extraction, run `python -B extract.py index-dates.csv held-pdfs extracted --acquire`, match per-source SHA-256 with the ledger, and compare both extracted files. This uses six concurrent processes, Poppler, and only the 183 pinned links. The two clean local extraction passes were byte-identical. The scoring implementation reuses the hashed predecessor with only test years substituted; a separate SQLite date join matched both seasonal metrics and the gate. See the predecessor for the CC BY 4.0 discovery data attribution; held PDFs are separately attributed to NICC/NIFC through their ledger URLs. The per-region table, source omissions, and unscorable season dates are retained.
