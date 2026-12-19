# Planned FEMA mission duration is versioned, not observed recovery time

**One authentic historical example, no new training input.** The [GAO audit, Figure 13](https://www.gao.gov/assets/d19281.pdf#page=55) shows successive projected dates for a U.S. Coast Guard pollution-mitigation mission after Hurricane Maria. This is not a panel of missions, a record of actual work completion, or a signed obligation chain. We transcribed the dates only, no dollar fields.

| GAO-reported action date | Projected start | Projected end | End minus start, days |
| --- | --- | --- | ---: |
| 2017-09-27 | 2017-09-27 | 2017-10-30 | 33 |
| 2017-10-20 | 2017-09-27 | 2018-03-31 | 185 |
| 2018-01-10 | 2017-09-27 | 2018-03-19 | 173 |
| 2018-02-06 | Not shown | Not shown | Not scored |
| 2018-03-01 | 2017-09-27 | 2018-04-18 | 203 |
| 2018-03-20 | 2017-09-27 | 2018-05-18 | 233 |
| 2018-05-10 | 2017-09-27 | 2018-06-17 | 263 |

A day difference excludes the start-to-start zero-length endpoint convention; counting both endpoint dates would add one to each complete duration. The 33-day original plan and the last displayed 263-day plan differ by 230 days. This is **not** 230 extra days of outage or completed work. The January revision shortened the displayed plan by 12 days from the October version. The February action lacks both projected dates in this figure; that absence does not certify either continuation or change. The example therefore rejects both “use the final end date as the initial plan” and “plans only get longer.”

The [DR-4339 notice](https://www.govinfo.gov/content/pkg/FR-2017-09-28/html/2017-20737.htm) records declaration on September 20, 2017. The first action shown is September 27, strictly after declaration +72 hours at day-level resolution. In the replay the action-date-only view cannot supply a duration at either cutoff. Later date-only examples reconstruct an administrative timeline, not auditable availability. The GAO report was [published and released on April 24, 2019](https://www.gao.gov/products/gao-19-281); its own public clock cannot support any 2017/2018 decision. Earlier in-agency or public records could exist, but none were authenticated here. Neither a current row refresh nor a date of obligation would be a historical issue or receipt clock.

## Implication for authentic acquisition and training-only synthesis

The [2024 FEMA policy](https://www.fema.gov/sites/default/files/documents/fema_policy-104-010-3_mission-assignments_2024.pdf#page=4) treats Federal Operations Support and Direct Federal Assistance differently. It allows different periods by category, purpose and conditions, and discusses qualifying extensions; do not infer historical bounds by applying this policy retroactively to the 2017 example. The public data dictionary could not be verified directly in this pass; no broad mission rows or embargoed outcomes were fetched. [The Stafford Act publication rule](https://www.fema.gov/sites/default/files/documents/fema_stafford_act_2021_vol1.pdf#page=78) for qualifying larger assignments is neither a receipt log nor a representative sampling frame across all six funding bands.

For the six-band work, first lock a pre-FY2025 declaration roster selected under a documented coverage rule. Obtain exact mission IDs, mission type, amendment numbers, date-vintaged projected start/end and approval/receipt evidence. Track separately: observed physical damage by infrastructure type, service disruption/recovery with its own clocks, initial planned duration, revised planned duration, actual eligible work completion and reporting coverage. Missing documents and “a mission has not yet been issued” must be different states; don't substitute a future plan or a zero-day plan. Match within disaster episode and hold out whole episodes. Use matched no-duration and mission-type-only comparators before crediting duration. If a training-only synthetic model is later used, generate initial plans and an observation mask conditional on already available evidence; let later revisions depend on information arriving afterwards, allowing shortening as well as extensions. Do not treat generated plans or implied funding labels as historical observations, or resample all amendments as independent disasters.

Run `node verify.mjs` to reproduce [the date-only replay](result.json). The duration arithmetic was also checked using a separate manual Gregorian day-ordinal implementation. No new target, FY2025 outcome, synthetic fit, or improvement is claimed.
