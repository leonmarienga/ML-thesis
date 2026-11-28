# Historical landfall cutoffs for the DOE outage feasibility study

This completes the clock-anchor step without opening any outage reports or FEMA outcomes. The [prior DOE inventory](https://github.com/leonmarienga/ML-thesis/tree/ba8dc6574a878190a46e1e3b7b7b338991a2393b/research/followup_20261128/doe_situation_index) identifies 12 archived series and a separate supplemental Helene case. Each of those 13 events now has an explicitly labeled earliest U.S. state or inhabited territory landfall from its National Hurricane Center Tropical Cyclone Report. The [anchor ledger](results/landfall-anchors.csv) pins each official PDF URL, SHA-256, seasonal index SHA-256 and source page. The [cutoff ledger](results/research-cutoffs.csv) fixes the +24, +48 and +72 hour timestamps and oldest eligible observation clocks (inclusive cutoff minus 24 hours). It marks issuance, observations and public availability unevaluated.

The primary NHC host had returned 403. This run retrieved the actual official seasonal indexes 2019–2024 and 13 reports from NOAA's public [NHC operational web host](https://prod-west-nhc.woc.noaa.gov/data/tcr/index.php?basin=atl&season=2020). Each physical anchor was transcribed from a labeled landfall row in Table 1. Source-page checks require a matching UTC day/minute, wind field and nearby location-specific landfall label. No results were inferred from a date-only index. The first attempt at Dorian hit the local 20 MB file cap; the verified PDF was 23,621,674 bytes and was fetched within a revised bounded cap.

## Why the anchor definition matters

- **Dorian:** St. Croix, U.S. Virgin Islands, on August 28 at 15:30 UTC, not Cape Hatteras on September 6. Those named origins differ by 213 hours.
- **Sally:** Cutler Bay, Florida, on September 12 at 06:00 UTC, as a tropical depression, not the later Gulf Shores, Alabama, hurricane landfall on September 16. Those origins differ by 99 hours 45 minutes.
- **Ian:** The Dry Tortugas, Florida, on September 28 at 02:00 UTC, not Cayo Costa the same day at 19:05 UTC. Those origins differ by 17 hours 5 minutes.
- **Fiona:** Puerto Rico supplies the qualifying U.S. jurisdiction. The rule does not require a U.S. mainland crossing.

These are different physical definitions, not edits to match the availability of a DOE report. See [selection rule](SELECTION_RULE.md) and [boundary cases](PROTOCOL_ADDENDUM.md). NHC Tropical Cyclone Reports are retrospective post-event analyses. These timestamps define **historical study origins only**, not contemporaneous alert or decision clocks, nor observed distribution needs.

## Nominal index demonstration and remaining gate

For supplemental Helene only, the latest internally consistent index clocks at +24, +48 and +72 hours correspond to editions 1, 2 and 3 in the published DOE index. Each index clock is 7 hours 10 minutes before its cutoff. This [nominal example](helene-index-demo.csv) does not establish the relevant report edition was publicly available at any of those cutoffs, whether it carried the relevant geography, or whether its within-report observation was recent enough. The two prior index date conflicts were not repaired. No strict availability rate was measured.

Reproduce with Python standard library, curl and Poppler pdftotext; the same pinned source set rebuilt the two CSVs byte-for-byte. See [verification log](VERIFY.txt). Sources for the Helene demo are the [pinned prior index ledger](https://github.com/leonmarienga/ML-thesis/blob/ba8dc6574a878190a46e1e3b7b7b338991a2393b/research/followup_20261128/doe_situation_index/results/index-links.csv).

```bash
bash fetch.sh /tmp/doe-anchor-sources
python -I -S build_cutoffs.py /tmp/doe-anchor-sources /tmp/doe-anchor-cutoffs
python -I -S check_clock.py /tmp/doe-anchor-cutoffs
```

The next gate is separate: predeclare geography, reconcile shared report editions, and confirm issue, observation, and first-public evidence before any outage value is read. All FY2025 outcomes are untouched. No funding, exposure, relief demand or model performance claim is made.
