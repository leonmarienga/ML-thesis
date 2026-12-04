# RQ5 three-regime scorer integration: offline fictional microcases

**Implemented and tested, synthetic only.** This fixture joins the previously isolated [common evaluator](../rq5_common_score/REPORT.md) to three separately budgeted, ordered scripted rollouts. It is a portable local command, not a participant application, access-control layer, registered analysis or deployed optimizer. The AI-only plans are fixed stand-ins, not outputs from a learned model.

Each regime starts from six units of the same one-commodity stock and sees the same RED/BLUE/GREEN case definitions in the same order. The receipt pins each shared case by compact sorted JSON SHA-256 (excluding the regime-specific remaining stock, which is logged separately). The hybrid script must show draft before advice; the unaided script has a review marker but no advice; the fixed AI-only script has a model marker and no human draft. These are sequence checks, not proof of actual disclosure/access enforcement or comparable review times.

Only an accepted final shipment depletes that regime's stock, and depletion uses quantities sent rather than quantities delivered. In this fixture, invalid or absent submissions cause no dispatch and the next packet proceeds with remaining stock. This continuation rule is a declared fixture assumption, not an approved estimand or a real-world prescription.

| Regime | RED primary and remaining stock | BLUE state and remaining stock | GREEN state and remaining stock |
| --- | --- | --- | --- |
| Scripted unaided | 1/4; 3 | Feasible, primary 0; 2 | Infeasible; 2 |
| Fixed independent AI stand-in | 3/8; 1 | Feasible, primary 0; 1 | Feasible, primary 0; 0 |
| Scripted hybrid | 1/4; 2 | Infeasible; 2 | Missing, no score; 2 |

For unaided BLUE, the closed positive-need zone keeps minimum coverage at zero although one unit reaches the other zone. Hybrid BLUE is rejected for shipment on the closed route and leaves inventory unchanged. Hybrid GREEN is missing and has a null score, not a dispatch of zero units. These scripted differences are checks, not comparative findings.

## Clean reproduction

Only Python stdlib and the files in this directory are needed. Vendored scorer is byte-identical to Git blob 473dd01760a5d1dc8f5ea433461aa82081f9a2ea. In a clean directory:

```sh
sha256sum -c SHA256SUMS
python3 -B -m unittest -v test_arm_replay.py
set -o pipefail
python3 -B arm_replay.py | cmp - example_receipt.json
```

On Python 3.12.16, the independent rational oracle agreed on feasibility, pre/post stock, primary and weighted deliveries at all 140,625 packet decisions across 46,875 generated three-packet sequences (three regime labels, same 25 available plans per packet). It does not import the production evaluator; it uses one-commodity formulas specific to the three cases. The tests also mutate only HYBRID RED, confirm byte-equivalent serialized unaided and AI-only outputs, reject out-of-order exposure and malformed missing sequences, and differentiate feasible zero, infeasible and missing. This is single-platform fixture verification; repeated shapes are not independent cases or useful sample size. The complete fixture contains no funding data, participant input, networking or external libraries. No frozen benchmark or FY2025 record was accessed or changed.

Next gate: wire a comparable, approved case bank and genuine fixed AI-only policy to a shared evaluator in an offline rehearsal, then test authenticated disclosure and write-once timestamps using fabricated sessions only. Scoring an actual study requires supervisor/ethics approval, explicit missingness and timing rules, approved storage and participant access.
