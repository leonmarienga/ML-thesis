# Stawamus: exact clock offset, no same-time discharge match

**Authentic one-hour source check, not verification of a warning or time of receipt.** The [BC River Forecast Centre bulletin](https://bcrfc.env.gov.bc.ca/warnings/advisories/FWN_2026_11_11_0830_SC_VI_UPG.pdf) prints 08:30 November 11, 2026 and reports **88.6 m³/s** at Stawamus River at Highway 99, WSC **08GA076**, as current gauge conditions; it provides no sample or feed-version time for that figure. This South Coast regional warning is not an exact forecast of a Stawamus stage crossing. No Kingcome or Koksilah rows were joined.

The bulletin heading lacks a zone. The [BC civil-clock rule](https://news.gov.bc.ca/releases/2026AG0013-000209) keeps coastal civil time at UTC−07:00 that November. The downloaded PDF's own creation metadata is 08:25:18 with offset **−07:00**, providing separate, compatible corroboration, not proof of public receipt or original publication. With the local-time interpretation, the heading’s UTC equivalent is **15:30**. A stale −08:00 winter rule would assign **16:30 UTC**, outside rather than near the fixed comparison window.

The [ECCC real-time CSV service](https://wateroffice.ec.gc.ca/services/index_e.html) documents UTC and discharge unit-value parameter 47. The fixed 15:00–16:00 UTC query returned all 13 exact five-minute samples for 08GA076, marked **provisional**. The capture gives **73.0 m³/s** at the converted heading minute and a window range of **68.0–81.9 m³/s**, with no exact match to the bulletin's one-decimal figure. The issue-minute difference is 15.6 m³/s. This is **not** a forecast error, nor proof that the bulletin was wrong, late, or sourced from the 15:30 reading: the sampled instant used by its author, first public issue/receipt, earlier feed revisions, and causes of disagreement are unknown. No broader window was searched to find a post hoc agreement, and approval and qualifier codes were not reinterpreted.

## Reproduction

The compact [exact provisional CSV](gauge.csv) is pinned, and the original upstream URL and PDF SHA-256 are recorded by [the replay](CHECK.json). Restore the exact original PDF locally; the branch does not republish that PDF. With Poppler and Python:
```sh
python -B -I -S audit.py bulletin.pdf gauge.csv | cmp - CHECK.json
```
The audit keeps the original heading, civil offset, PDF creation timestamp, independent UTC gauge observations and unknown publication clocks distinct. No training targets, Track A changes, protected outcomes, operational decisions, casualty or need estimates. This remains a source fixture outside the sealed manuscript package.
