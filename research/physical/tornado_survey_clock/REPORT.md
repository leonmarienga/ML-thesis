# RQ2: Dated NWS tornado survey text and the geographic-support gate

This audit follows the three fixed line IDs in the [historic DAT audit](https://github.com/leonmarienga/ML-thesis/blob/c024744/research/physical/tornado_dat_vintages/REPORT.md). It compares archived versions of NWS Public Information Statements with that database projection. It is a focused four-document, one-outbreak comparison, not a complete search for the earliest statement, a public delivery replay, or four independent events.

| NWS document | Printed issue UTC (WMO heading agrees) | Length, miles | Geographic scope against selected DAT line |
|---|---|---:|---|
| [MEG West Tennessee update](https://mesonet.agron.iastate.edu/api/1/nwstext/202112132208-KMEG-NOUS44-PNSMEG) | 2021-12-13 22:08 | 71.6 | Newbern to Paris Landing; segment, not Newbern to Elkton |
| [PAH western Kentucky preliminary survey](https://mesonet.agron.iastate.edu/api/1/nwstext/202112152158-KPAH-NOUS43-PNSPAH) | 2021-12-15 21:58 | 128 | Cayce area to Bremen area; the document explicitly notes continuation into Louisville's area and uncertainty about the Tennessee start |
| [MEG Craighead–Obion survey](https://mesonet.agron.iastate.edu/api/1/nwstext/202112162202-KMEG-NOUS44-PNSMEG) | 2021-12-16 22:02 | 80.3 | Named path is compatible with selected 1326700; distance methodology and geometry equality are not verified |
| [OHX Newbern–Elkton update](https://mesonet.agron.iastate.edu/api/1/nwstext/202112281540-KOHX-NOUS44-PNSOHX) | 2021-12-28 15:40 | 122.9 | Named endpoints align with 1293083; precision is consistent with the Jan 1 DAT attribute 122.9058, but product derivation is unknown |

The [NWS Memphis retrospective](https://www.weather.gov/meg/dec102021tor) reproduces the first and third statements' timestamps and lengths; the [NWS Nashville retrospective](https://www.weather.gov/ohx/20211211) reproduces the fourth. The IEM downloads preserve original NWS headings; their date is not a measured first-public or recipient timestamp. The contemporary PNS and the present-day retrospective web page have different edition identities.

At December 12 00 UTC, zero of these four documents are dated by cutoff. At December 17 00 UTC, three are dated by cutoff, but DAT returns only the western Kentucky line of the three fixed IDs; its 165.6503 miles must not be attributed to the 128-mile PAH product. The Newbern and Craighead statements precede that cutoff even though their corresponding DAT IDs do not appear at it. By January 1, all four are dated and all three lines are returned. DAT's 81.2371 miles for Craighead–Obion still cannot replace the separately issued NWS 80.3-mile estimate. Do not infer tornado growth or a measured severity jump by subtracting overlapping-but-different support lengths.

## Reproduction and scientific boundary

Raw `raw/*.txt` files are exact copies of the four linked NWS text product responses; `SHA256SUMS` pins them. Obtain `research/physical/tornado_dat_vintages/HISTORY.tsv` at `c024744` (SHA-256 `7cf5ad40bd6bbbcef264b9d709fe1f87de468b08fdb78051239ff14ac0580e42`), then run `python -B -I -S replay.py HISTORY.tsv | cmp SCREEN.tsv -`. Script checks WMO/header vs local time, heading, endpoints, lengths, and the exact DAT input, then regenerates twelve documentary/snapshot comparisons. Tested in a fresh directory; an edited archived product failed the digest gate. The retrospective Memphis/Nashville cross-check does not provide a second independent measurement.

The four values may be recorded as dated post-event survey evidence with their own support definitions. None passes a direct operational recipient-availability gate. No timing of operational use, official complete inventory, utility to funding prediction, or model accuracy was established. No FY2025 evidence or outcome access.
