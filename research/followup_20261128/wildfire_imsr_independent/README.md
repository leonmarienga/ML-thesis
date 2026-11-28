# Independent wildfire personnel validation: date and version inventory

No later personnel forecasts were scored in this checkpoint. The [frozen validation plan](PROTOCOL.md) retains all ten GACCs, the original rule, and the original two per-season advancement thresholds. It distinguishes next-report reconstruction from real-time use. For exact reporting scope and the historical pilot see [the predecessor](../wildfire_imsr_personnel/README.md).

- The [NICC index page for 2022](https://www.nifc.gov/nicc/incident-information/imsr?page=2) has one candidate per daily filename for 89 out of 94 dates including July 30–31; 5 have no matching link on that page. Three consecutive single-link reports would cover **at most 85 of the 92 target days**. The [2024 page](https://www.nifc.gov/nicc/incident-information/imsr?page=1) has 94/94 single-link dates; the corresponding upper bound is 92/92. These are path-derived identifiers, not confirmed document dates, regional counts, or report availability. None had multiple canonical links in the two captured pages. A blank date is not proof no report ever existed.
- The [2023-08-01 URL](https://www.nifc.gov/sites/default/files/NICC/1-Incident%20Information/IMSR/2023/August/IMSR_CY23_08_01_23.pdf) and [suffix variant](https://www.nifc.gov/sites/default/files/NICC/1-Incident%20Information/IMSR/2023/August/IMSR_CY23_08_01_23_0.pdf) are different full PDF bytes but yielded byte-identical first-page Poppler layout text, including the date, issue and resource table. PDF modification time and suffix therefore must not be substituted for release evidence. No claim is made about page or byte equivalence elsewhere. The [2021-12-24 public report](https://www.nifc.gov/sites/default/files/NICC/1-Incident%20Information/IMSR/2021/December/20211224IMSR.pdf) prints 0730 MDT but says 0730 Mountain Time for the winter posting cadence; preserve literal 13:30 UTC and Boise winter civil 14:30 UTC separately. The actual public posting clock is unknown.
- **Predecessor sensitivity, not a new validation:** In the pinned historical regional table, ONCC and OSCC account for 77.40% (2020) and 89.15% (2021) of the net sum of ten-region MAE reductions. The other eight regions have descriptive reductions of 5.36% and 1.70%, respectively. A join to the pinned case ledger confirmed all 13 excluded 2021 dates are shared by all ten regions. The original comparison and advancement decision remain as written. Report geographic heterogeneity without changing the target region set.

## Replay

Download the two public archival index pages as `page-1.html` and `page-2.html`, then run:

```sh
python -I -S index_gate.py /path/to/index-pages replay
cmp index-summary.json replay/index-summary.json
sha256sum replay/index-dates.csv
```

Both offline enumerations were identical. Archive HTML hashes are in the [summary](index-summary.json). The captured path/date ledger SHA-256 is `30db5590ccb781925c4b4d618c4dc3bb132e0b2e35873e58f82e5c2fc6ee1b16`. Paging is mutable; if HTML or dates differ, preserve a new acquisition and do not silently overwrite this comparison.

PDF fixture SHA-256, in URL order above: `afdbb87a2381f3a81128378b53306cdfd4acce9154fc98146dcd90622186ff37`, `21faf5175ffe6a9a8917f89913c439fc94f25263ceb6f31c21e3cf84052fcb11`, `78d7444366861be406018f5a225bc1a40fe481df7759951ead61d1b302f45a49`. Reproduce with `pdftotext -f 1 -l 1 -layout`. No FY2025 records, FEMA data, new seasonal scores, or participants.
