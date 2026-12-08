# Hurricane Maria: a Mission Assignment estimate is not a signed obligation

[GAO-19-281, Figure 13, printed p. 49](https://www.gao.gov/assets/d19281.pdf#page=55) traces one Coast Guard pollution-mitigation mission in Puerto Rico using Coast Guard contract documentation. The typed CSV contains seven dated lines: one issue and six amendments. It preserves every blank in the figure for estimates or projected dates. This is a single task in one historical disaster, not an assignment ledger or an independent validation event.

## Reconciliation

Three reported proposed cost levels are $20.0M, $27.2M and $35.0M. The two shown increases ($7.2M and $7.8M) reconcile exactly to a $15.0M rise across displayed cost estimates. Summing the three levels would give $82.2M, a meaningless repeated-snapshot total. Four date-change rows do not show a cost: no numerical amount or zero event is imputed. The latest *shown* estimate is $35.0M; the source does not make it a closing balance, final paid amount or legally binding actual total.

Projected dates follow another sequence: four extensions and one 12-day shortening, with the February cost-only entry having no dates printed. Net movement from first projected end to last projected end is +230 days, from 30 October 2017 to 17 June 2018. Document dates preceded the previously displayed projected end by 10, 80, 18, 29 and 8 calendar days for the five changes to that date. These are documentary separations, not recipient notice lags, exact availability times, contractor demobilization durations or actual mission completions. GAO separately describes uncertainty about continuation, reinforcing the distinction.

[GAO-19-296](https://www.gao.gov/products/gao-19-296) describes a different scope: electricity restoration and both direct federal assistance and grants. Its USACE electricity scope and regional estimates cannot fill blanks in this Coast Guard pollution series. An agency name, an event name or a dollar field alone never establishes a cross-ledger join.

## Admission gate

Retain as a narrative source and a tested example of mixed administrative clocks. Accept no signed financial observation: no stable assignment/amendment/transaction identifiers, signed obligation/deobligation amounts, accounting-effective dates, original amendment signatures, date-as-of ledger or full declaration coverage were supplied by the figure. Accept no operational feature: report documentary dates are not recipient receipts. Keep effectivity dates, estimates, signed changes, net obligations, eligible costs, paid reimbursements and contracting expenditures in separate fields. Do not treat an estimate as an upper bound without independently established rules and complete records; do not treat money as relief demand. No training or evaluation, requests to third parties, FY2025 data access or changes to frozen Track A or the sealed review edition.

Replay the typed extraction with `python -B audit.py | cmp - metrics.json`. The date and amount arithmetic is verified from the figure transcription; original contract documents were not accessed.
