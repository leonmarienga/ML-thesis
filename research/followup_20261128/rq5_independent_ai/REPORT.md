# Independent integer AI-only dispatch path for the fictional tabletop

**Implemented, executed and independently checked.** The previous [three-arm replay](../rq5_arm_replay/REPORT.md) demonstrated isolated stock accounts with pre-scripted AI-only shipments. This adds a bounded algorithmic AI-only comparator that actually selects integer actions. It is a research fixture, not a trained prediction model, WSGI integration, or evidence about people.

The [locked protocol](PROTOCOL.md) enumerates 36 two-packet fictional scenarios. Each first-stage AI action sees one packet and its own inventory, not the second packet or any human draft. It maximizes worst-served positive-demand zone coverage, then weighted arrivals, then ships fewer units where tied and uses canonical ordering. Each action is scored and filtered by the unchanged [common scorer](../rq5_common_score/score_dispatch.py), using the same denominator even if one route is closed. Stock falls by shipped integer units rather than observed arrivals. The scorer is source-hash pinned at entry; no change to Batch 14 or the operational prototype.

All 12 fixed-first-packet and inventory groups retain the exact same first action across the three different futures. In the separate scripted-path witness, the hybrid first draft and final are changed, but the second requested final remains (1,1). After the larger hybrid first dispatch it is infeasible; after the smaller one it is feasible. The independent AI keeps its own (2,2) then (0,1) choices irrespective of either draft/final state. The unaided trace is a scripted fixture, not observed human behavior. The hybrid fixture does not estimate the effect of advice.

In 26/36 constructed scenarios the sum of the two minimum-service scores matches a fully informed planner that knows both packets before committing. Gaps are 1/4 in four cases and 1/2 in six. Example: at stock 4 with partial early arrival and fully open later routes, the causal plan ships (2,2) immediately and (0,0) later, with scores 1/2 and 0; the fully informed solution holds stock, yielding scores 0 and 1. This illustrates a tradeoff, not a recommendation to delay aid: equal packet weighting and the staging constraint are chosen assumptions, and the future-informed outcome is not available to a real comparator. A causal inventory reservation policy with locked expectations and sensitivity to the cost of early delay is a separate research question.

An independent implementation reconstructs all 72 trajectories using feasible integer intervals and exact half/quarter-unit accounting rather than the common scorer. The [result ledger](results.json) preserves all cases, including the ten gaps. A clean copy reproduces both result files byte-for-byte and a modified scorer copy is refused.

```bash
sha256sum -c SHA256SUMS
python -B -I -S rollout.py ../rq5_common_score/score_dispatch.py | cmp - results.json
python -B -I -S verify.py results.json | cmp - CHECK.txt
```

No participant records, allocation field effects or funding outcomes. Remaining gates: freeze case bank and fair time/information parity, integrate an independent AI-only rollout into the end-to-end app and pre-approved study design, validate persistent state and operational scoring, and secure institutional ethics and supervisor approval before any recruitment.
