# Helene outage percentages: one archived edition fails the same-denominator check

**Result.** The North Carolina row in DOE Helene report #4 is incompatible with the other four editions under a fixed denominator and conventional visible rounding. Georgia, South Carolina, and Florida pass this arithmetic consistency screen. Passing does not authenticate a reporting footprint. Failing does not identify whether the source contained a typo, changed scope, mixed vintages, or used a different definition.

DOE table editions [#2](https://www.energy.gov/sites/default/files/2024-09/TLP%20CLEAR_Helene_ESF%2012-Sit%20Rep_092824_PDF.pdf#page=2), [#3](https://www.energy.gov/sites/default/files/2024-09/TLP%20CLEAR_Helene_ESF%2012-Sit%20Rep_092924.pdf#page=2), [#4](https://www.energy.gov/sites/default/files/2024-09/TLP%20CLEAR_Helene_ESF%2012-Sit%20Rep_093024.pdf#page=2), [#5](https://www.energy.gov/sites/default/files/2024-10/Hurricane%20Helene%20Situation%20Report%205.pdf#page=2) and [#6](https://www.energy.gov/sites/default/files/2024-10/Hurricane%20Helene%20Situation%20Report%206.pdf#page=2) report North Carolina counts/shares of 670,224/13%, 582,386/11.4%, 457,608/19%, 416,265/8.2%, and 333,662/6.6% respectively. Both the visible #4 typeset table and its summary confirm 19%; it is not an OCR-only artifact. Treat this as a focused follow-up to [the infrastructure clock audit](../rare_band_infrastructure_clocks/REPORT.md). The other three states are documentary checks in the same event, not independent disaster controls.

If the displayed percentage p is rounded to the nearest visible unit, the closed sensitivity interval for the exact rate is p ± half that unit (0.5 percentage points for an integer, 0.05 for one decimal). Divide the count by the interval endpoints in reverse order, then use feasible integer denominators. Treat an explicitly printed <1% cell as a strict upper bound on rate, not as a rounded point value. Rounding conventions are an assumption, not a provider-certified format. The code also repeats the intersection allowing ±1 absolute percentage point for all numerical cells while preserving explicit inequality cells.

| State | Fixed integer denominator consistent with reports #2–6 | Leaving out #4, diagnostic only |
|---|---:|---:|
| Florida | 10,962,928–11,290,179 | 10,962,928–11,290,179 |
| Georgia | 4,832,911–4,850,418 | 4,832,911–4,850,418 |
| South Carolina | 2,860,800–2,862,779 | 2,860,800–2,870,163 |
| North Carolina | none | 5,086,341–5,094,076 |

The isolated North Carolina #4 row implies 2,346,708–2,473,556, disjoint from the other editions even under the wider assumption. The separate % restored field is not the same metric: #4's 54.4% rounds from 1 − 457,608 / 1,004,273, where the denominator is the reported storm peak, not the number of state customers. That relationship does not independently verify the outage count. [EIA 2024 annual statistics](https://www.eia.gov/electricity/sales_revenue_price/pdf/table_1.pdf#page=1) cover a different reporting frame (5,827,720 NC ultimate customers, including 5,067,762 residential); neither can silently supply the missing DOE footprint or reconcile a concurrent outage count.

**Disposition:** Retain the original printed records with issue and observation clocks. Exclude the North Carolina percentage trajectory from comparable features or synthetic targets; do not overwrite #4 using a neighboring band or a different source universe. An unverified publishing clock remains a separate bar. No numbers here measure household need, destroyed assets, funding or relief performance. No test split, FY2025 record, or model touched.

Run `node audit.mjs`. It reads [the 20 source rows](records.json), checks all integer endpoints against the direct inequalities, reproduces the intervals, and enforces the North Carolina incompatibility under both rounding assumptions. No network needed.
