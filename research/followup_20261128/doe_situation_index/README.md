# DOE hurricane situation report index audit

The [DOE CESER storm archive](https://www.energy.gov/ceser/storm-situation-report-archive) contains a useful set of report links, but the index pages alone do not establish when a historical outage measurement was first public. This audit followed all 12 event pages from the archive and their seven matching listing companions, including four additional pagination pages. The [Helene index](https://www.energy.gov/ceser/hurricane-helene-situation-reports) was a separate supplemental documentation case. The 25 requested resources were index HTML only. No linked bulletin body, outage observation, funding outcome or declaration record was opened for the audit.

| Inventory unit | Finding |
| --- | --- |
| Main archived event pages | 12, with supplementary index navigation where present |
| Archive event–URL rows | 165 (146 distinct URL strings) |
| Archive issue-clock classification | 0 explicit indexed issue clocks; 42 date-only links; 123 without a qualifying issue date/time field |
| Shared cross-event URL strings | 19: six Ida/Nicholas and 13 Sally/Laura; not independent copies |
| Supplemental Helene | 15 links in an issue date/time table; 13 internally consistent date/time pairs and two held for weekday/date conflicts |

The 42 dates are dates appearing in qualifying report labels or nearby report descriptions, not evidence of first posting. The archive covers events selected by DOE, not all tropical storms, jurisdictions, outages or FEMA declarations. A PDF URL and an article URL can point to the same underlying edition, so the counts are not unique reports. A number reused across URLs may represent aliases or different editions; the index does not resolve it. Conversely, an unseen number does not show absence of a report. Do not substitute current HTTP timestamps, filenames or article listing dates for verified publication clocks.

The 12 event pages are Barry, Delta, Dorian, Fiona, Ian, Ida, Idalia, Laura, Nicholas, Sally, Zeta and Isaias. The main and companion pages expose complementary links, so auditing just front pages undercounts visible coverage. Shared URLs are recorded separately from the optional title/URL hint that identifies a joint report. Where the source does not give an exact sequence number, the ledger keeps it unresolved instead of inventing one.

## Calendar conflict, not a correction

Helene's index gives numbered issues #6 and #7 respectively as **Tuesday, October 2, 2024** and **Wednesday, October 3, 2024**. The weekdays for those numeric dates were Wednesday and Thursday. The ledger retains the two raw labels and stated EDT times but issues **no normalized UTC value** for either. These could be weekday errors, date errors, or another indexing problem. A filename or inferred cadence would not resolve them. This does not invalidate the other 13 nominal clocks; it also does not prove those 13 documents were publicly available at issue time.

## Reproduction and next gate

Run in Python with lxml installed (verified with 6.1.1), using a fresh output directory. The capture hashes are raw archive HTML identities, not assertions that the webpages are immutable. Only derived metadata, not captured HTML or third-party documents, is included here.

```sh
python -I -S fetch.py /tmp/doe-ceser-html
python -B inventory.py /tmp/doe-ceser-html /tmp/doe-ceser-inventory
python -B check_inventory.py /tmp/doe-ceser-inventory
```

See [frozen retrieval scope](SCOPE.md), [URL ledger](results/index-links.csv), [event summary](results/event-summary.csv), [shared link audit](results/shared-across-event-pages.csv) and [validation](VERIFY.txt). [Proposed pre-value stage](NEXT_STAGE.md) separates a retrospective landfall anchor, bulletin issuance, within-report observation, independently corroborated first posting and geographic/customer coverage. No strict decision-time feature passes on this evidence alone. No model or archived benchmark was changed, and the reserved FY2025 outcomes were not accessed.
