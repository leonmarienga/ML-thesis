# Ian: higher average does not identify which mission type was typically more expensive

The [FEMA situation report, printed page 28](https://content.govdelivery.com/attachments/USDHSFEMA/2023/02/16/file_attachments/2412461/DR4673_SitRep_22%2002162023.pdf#page=28), reports 25 DFA assignments totaling $195,849,463 and 133 FOS assignments totaling $125,163,830 for Ian DR-4673-FL. Their displayed totals divided by counts are approximately $7.83M and $0.94M, respectively (8.32×). DFA includes state share, whereas the FOS figure is from a different category; the federal DFA share alone was $194,658,555, or $7.79M per reported assignment. The [accounting audit](../ian_sitrep_reconciliation/REPORT.md) distinguishes these administrative day-140 snapshot fields from available obligations and a comparable final net target. They are not records of the assignment-level distribution.

## What the same counts and totals allow

Temporarily assume the reported total is the exact sum of the corresponding count of nonnegative whole-dollar assignment amounts. This is a deliberately simplified thought experiment, not a verified accounting identity across actual assignment records. Under it, the following *sharp mathematical ranges* follow. They are not estimated counts or confidence intervals.

| Assignment-level threshold | FOS count possible | DFA count possible |
|---|---:|---:|
| ≥$100,000 | 1–133 | 1–25 |
| ≥$1,000,000 | 0–125 | 1–25 |
| ≥$50,000,000 | 0–2 | 0–3 |
| ≥$200,000,000 | 0–0 | 0–0 |
| ≥$500,000,000 | 0–0 | 0–0 |
| ≥$1,000,000,000 | 0–0 | 0–0 |

For total S, count n and positive integer threshold x, at most min(n, floor(S/x)) assignments can reach x. At least one must reach it only if S exceeds n(x−1), since otherwise all values can be below x. The executable replay constructs allocations achieving both endpoints in all 12 data cells. A separate exhaustive partition check verifies the formulas for 520 small cells. If negative signed rows can enter, this nonnegative bound does not apply to those transaction rows; the unit must be the reconciled assignment, not each amendment.

The aggregate can be produced by one very large and many tiny DFA assignments, with FOS amounts distributed nearly equally, or by one very large FOS assignment with DFA amounts similarly spread. Both possibilities can have strictly positive values throughout. They give opposite median rankings without changing the reported totals. So the 8.32× comparison refers only to these category averages, not to a typical assignment, nor to infrastructure tasks such as debris removal, temporary power or logistics. No actual per-mission values were reconstructed.

## Admission for a DFA specialist

Do not compare DFA dollar bands assigned to individual missions with thesis funding bands assigned to entire declarations. Build a two-level ledger with a stable assignment ID, exact declaration and episode ID, official category, a separate task classification, an as-of cutoff and a signed amendment chain. Count each assignment once. Store applicable federal and state shares separately, and preserve an unknown case when the classification, chain or denominator is unresolved. A single snapshot cannot populate the cross-tab of DFA bands against revised disaster Bands 5 and 6. A sound cross-tab requires actual signed declaration-level DFA totals for the predeclared cohort and a common maturity rule. Using completed DFA dollar totals to predict their own containing total would be a retrospective component analysis, not a valid early classifier. No admissions, rerun, improvement or FY2025 outcome access.

Run `node verify.mjs` and compare [result.json](result.json). It contains only the authentic published aggregates and derived identification ranges, not a synthetic training dataset.
