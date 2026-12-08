# Fictional tabletop scoring: a stock receipt can narrow, but need not fix, missing results

**Executed and independently verified.** This extends the earlier [missing-score
box bounds](../rq5_attrition/REPORT.md) with constraints from an observed process.
A stock receipt means the aggregate quantity left after the session, not
the content of any missing decision. The [locked protocol and fixture](PROTOCOL.md)
use four fictional sessions, three ordered packets per session, independent
stock per arm, two positive-demand zones and integer no-waste shipments.

For a hidden committed plan, enumerate every feasible shipment pair allowed by
the route and the session's remaining inventory. Retain an exact, admissible
ending balance only if it is compatible with the preserved observations. Compute
the minimum and maximum full-ledger hybrid-minus-unaided mean over the possible
completions. Use six planned packet scores per arm regardless of the number
hidden. A timeout or truly uncommitted plan is not a hidden commitment here.

| Fictional masking condition | Score-only box | Known stock and observed plans | Plus available ending receipt(s) |
|---|---|---|---|
| Complete | [1/3, 1/3] | [1/3, 1/3] | [1/3, 1/3] |
| One hybrid commitment hidden | [1/6, 1/3] | [1/6, 1/3] | [1/3, 1/3] |
| Two commitments hidden in each arm | [1/36, 25/36] | [1/9, 1/2] | [7/36, 1/2] |
| Same, one ending receipt unavailable | [1/36, 25/36] | [1/9, 1/2] | [1/9, 1/2] |
| Entire hybrid session hidden | [1/18, 5/9] | [1/18, 13/36] | [1/18, 13/36] |
| Deliberately inconsistent receipt | [1/6, 1/3] | [1/6, 1/3] | **Refused** |

In the split-arms case, known-stock width is 7/18 and receipt-based width
is 11/36, a reduction of 1/12. The receipt changed the lower endpoint only.
Hiding an entire hybrid session left **217 of 1,278** budget-feasible shipment
sequences compatible with that receipt but did not reduce the score interval.
Counting fewer feasible trajectories does not guarantee a narrower score range.
All finite contrasts in this designed fixture remain positive; the point is
the width and fail-closed behavior, not a real or general sign result.

**Data governance implication.** For one hidden hybrid commitment, an exact
ending receipt reduced nine feasible paths to one. Such a receipt can make
a hidden choice deducible when combined with other records. In a real study,
do not publish or assume permission to retain linkable stock balances or infer
withdrawn choices. Only separately approved records may enter any restricted
analysis, and use wider honest bounds when an accounting receipt cannot be
used. This is not a disclosure-risk assessment of an actual dataset.

Two fresh enumeration runs match byte-for-byte. An independent dynamic program
aggregated path counts and score ranges by remaining stock after each packet.
It reproduced six masks, 24 session-mask cells and 147 reported comparisons
using standard-library exact fractions. It never outputs a completion for a
hidden plan. The inconsistent receipt is preserved as a rejected test.

```sh
sha256sum -c SHA256SUMS
python -B -I -S study.py | cmp RESULTS.json
python -B -I -S verify.py RESULTS.json | cmp CHECK.json
```

These are sharp bounds under the listed toy constraints, not confidence intervals
or a causal estimate. AI-only is not a participant arm or part of this missing
ledger experiment. No human recording, reconstruction, contact, deployment,
FY2025 outcomes or change to the sealed 69-page candidate.
