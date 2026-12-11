# Reconstructing four Katrina declaration snapshots from GAO’s rounded tables

**Disposition: authentic, dated corroboration; not admitted for model validation.** The four 2005 major declarations belong to one hazard episode. Unlike the earlier GAO-06-834 agency comparison, this source supports a declaration-grain reconstruction from a later accounting snapshot without allocating dollars by population, damage or need.

[GAO-12-838](https://www.gao.gov/assets/gao-12-838.pdf#page=24), printed page 18, dates its observed funding analysis to January 31, 2012. Table 1 note a ([printed page 14](https://www.gao.gov/assets/gao-12-838.pdf#page=20)) specifies one Katrina major declaration each in four jurisdictions. [FEMA’s combined declarations map](https://gis.fema.gov/maps/Combined_Dec_091105.pdf#page=1) identifies the four DR numbers. For each jurisdiction, [GAO Table 12](https://www.gao.gov/assets/gao-12-838.pdf#page=65) gives two otherwise corresponding rows, including and excluding Katrina. Match geography, accounting category and date, then subtract. These are inferred declaration-level amounts from printed cells, not a direct extract of the underlying ledgers.

| Declaration | Mission Assignments incl. / excl. | Difference | Conditional rounding interval | All DRF difference |
|---|---:|---:|---:|---:|
| DR-1602 Florida | 847 / 847 | 0 | −1 to +1 | 247 |
| DR-1603 Louisiana | 2,742 / 328 | 2,414 | 2,413 to 2,415 | 28,489 |
| DR-1604 Mississippi | 1,207 / 13 | 1,194 | 1,193 to 1,195 | 10,010 |
| DR-1605 Alabama | 383 / 320 | 63 | 62 to 64 | 1,023 |

USD millions, as of January 31, 2012; closed outer intervals assume each printed input was rounded to the nearest million. The endpoints are conservative and may not be attainable under a particular tie rule. A zero **difference between rounded cells** does not certify a zero underlying amount. The Florida interval is not truncated by imposing nonnegativity. Doubling the difference padding to ±2 million leaves every displayed threshold comparison unchanged.

The four Mission Assignment differences sum to 3,671 million, matching both national including-minus-excluding contrasts in [GAO Table 2](https://www.gao.gov/assets/gao-12-838.pdf#page=25): 4,143−472 and 5,761−2,090. All DRF gives 39,769 million from the state pairs versus 39,770 million from each national pair, compatible with separate rounding. The two national views overlap and are arithmetic reconciliation checks, not independent sources or extra episodes. Under the common-scope and nearest-million assumptions, intersecting the state-sum and national-difference ranges gives an episode Mission Assignment envelope of 3,670–3,672 million. This is a precision bound on the published snapshot, not on final net obligations.

**Consequence of using the wrong funding column.** At the ≥50 million threshold, three declaration snapshots pass using Mission Assignments versus four using the DRF grand total; at ≥500 million, two versus three. Florida is the clearest counterexample: 247 million in the grand-total subtraction, but equal rounded Mission Assignment cells. DRF spending measures do not estimate humanitarian need, economic damage or response effectiveness.

## Admission and reproducibility

The report uses retrospective FEMA data and does not publish a complete action-level signed history with adjustment, posting, stable assignment and coverage records. This January 2012 snapshot also comes after the study’s fixed 36-calendar-month target window and 90-day reporting allowance for the August 2005 declarations. It cannot certify levels at that window and is not a final-net floor. The snapshot date is distinct from report publication and historical public availability. No direction of subsequent change is established. **Zero new model-evaluation labels, zero demonstrations of out-of-sample skill**, and no FY2025 reads. Do not count four state declarations as independent episodes. Preserve the authentic snapshot for retrospective corroboration only; use exact DR numbers to target eligible archival evidence should a signed historical feed become available.

The two GAO renderings ([canonical PDF](https://www.gao.gov/assets/gao-12-838.pdf), [alternate rendering](https://www.gao.gov/assets/d12838.pdf#page=25)) were checked for column and row meaning; they are copies of the same report. The CSV contains 24 numerical input cells transcribed from these narrow tables, not the full report or authenticated raw-ledger bytes. A separate Decimal verifier recomputes the intervals and threshold results. Both transcripts print the same stored results on repeat in Python 3.12.16.

```sh
python3 -I replay.py | cmp RESULTS.json -
python3 -I verify.py | cmp VERIFICATION.txt -
sha256sum -c SHA256SUMS
```
