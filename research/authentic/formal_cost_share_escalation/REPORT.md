# Formal changes in federal cost share can move funding bands without changing workload

This is an **authentic administrative timeline plus a fictional accounting sensitivity**. It does not estimate why orders were extended, whether dollars were obligated, whether media attention had an effect, or whether an agency caused high costs.

## Official notices and policy clocks

| Declaration | Document and scope | Issued | Federal Register edition | Calendar days after declaration when issued |
| --- | --- | --- | --- | ---: |
| Ian DR-4673 | [Initial declaration](https://www.govinfo.gov/content/pkg/FR-2022-10-25/html/2022-23146.htm): general 75% provision with an initial 100% window of 30 days from the *incident start* for eligible debris and emergency protective measures including DFA. | Sep 29 2022 | Oct 25 2022 | 0 |
| Ian DR-4673 | [Amendment 4](https://www.govinfo.gov/content/pkg/FR-2022-10-25/html/2022-23151.htm): 30 additional days at 100% for that scope. | Oct 4 2022 | Oct 25 2022 | 5 |
| Ian DR-4673 | [Amendment 13](https://www.govinfo.gov/content/pkg/FR-2023-01-09/html/2023-00173.htm): 15 further days through December 7, as stated in the notice. | Nov 28 2022 | Jan 9 2023 | 60 |
| Maria DR-4339 | [Amendment 5](https://www.govinfo.gov/content/pkg/FR-2017-11-16/html/2017-24908.htm): 90% for qualifying Public Assistance, retaining previously approved 100% assistance and specifying grant conditions. | Nov 2 2017 | Nov 16 2017 | 43 |
| Maria DR-4339 | [Amendment 8](https://www.govinfo.gov/content/pkg/FR-2018-06-13/pdf/2018-12639.pdf#page=1): separate 100% extensions of 90 days for emergency power restoration and 120 days for emergency temporary power support and STEP. | May 23 2018 | Jun 13 2018 | 245 |

The Ian notices display 30 + 30 + 15 days. Preserve the explicit end date and do not rederive exact elapsed operational time or a period of performance from this arithmetic. Maria's two simultaneous, activity-specific extensions are not additive. The November Maria notice expressly cites infrastructure impact, debt burden and participation in alternate procedures; it does **not** measure media salience, distress or influence. These documents are later Register editions of official decisions, not exact historical first-public release or individualized receipt. Every extension in the table was issued after +72 hours and is disallowed from early features even if it later covered work retroactively. The initial declaration is a day-level decision record, not proof of who knew its terms at which hour. These notices do not provide comparable signed amounts or show that a cost-share window is an assignment's planned or actual duration.

## Exact fictional example with the work held fixed

For an illustrative single eligible scope with unchanged eligible gross cost C and no adjustments, the federal arithmetic is sC. A cutoff B is crossed when new share × C is at least B while old share × C is below B. For example, at $60 million gross, 75% is $45 million, 90% is $54 million, and 100% is $60 million. Physical damage and work are unchanged. This example is not a reconstruction of Ian or Maria. Comparing integer gross dollars with no rounding of the federal arithmetic, 75→100% can cross a $50M cutoff for gross costs $50M–$66,666,666, and a $200M cutoff for $200M–$266,666,666. [Result file](result.json) gives the exact intervals for four illustrative thresholds; they are not adopted DFA bin definitions. Use `node verify.mjs` to recalculate date lags, check interval endpoints, and reproduce the independent 240-cell brute enumeration.

## Implication for the escalation study

Track separate dated changes in eligible scope/workload, period of performance, federal percentage and financial amendments. To study moves between bands, enroll assignments by their initial scope and amount before observing their mature results. Compare signed initial and mature amounts at a common maturity, then match by activity, physical severity, coverage and availability. An observed change in federal share is a measurable administrative mechanism; severity and local recovery capacity can drive both that decision and spending. Only independently timed media or concern indicators could test predictive contribution, and that still would not identify a causal political or psychological effect. Treat amended terms known after the forecast origin as outcomes or later landmarks, not early features. No fit, new historical label, deployment, or FY2025 access.
