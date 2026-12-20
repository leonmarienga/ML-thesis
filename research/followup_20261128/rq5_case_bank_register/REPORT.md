# RQ5 common-case design gate (fictional rehearsal)

**Status: implemented and black-box tested for the fictional registration pattern; not a study registration or a participant result.**

## Purpose and fixed scope

Prior scripted comparisons exercised shared-stock trajectories and scoring. This fixture tests a different layer: the registration pattern for **independently reset cases**, before allocating any participant or running a comparator. It links calibration and rehearsal case IDs by declared scenario lineage and prevents declared sibling variants from crossing the split. No substantive scenario payload is frozen or validated. The four rehearsal lineages are distinct by construction, not evidence of statistical independence or real-world coverage. Real scenario lineage must be substantiated before registration.

A matched pair consists of two distinct scripted slots, one persistently unaided and one persistently hybrid, assigned identical case orders. A four-sequence Williams square with one matched pair per sequence gives each of four cases every position once and each directed immediate predecessor–successor pair once *within each arm*. An ordinary cyclic square balances positions but not directed adjacency; the test explicitly refuses it. Arm labels in the example are fixed, not randomized treatment assignments. In a future study, randomize slots to arms within the approved design, prevent advice exposure in the unaided arm, and analyze participant-level assignment with the repeated-case structure. Balanced first-order exposure does not guarantee absence of fatigue, learning, attrition, or higher-order practice effects.

The AI-only arm is one independent case-level replay slot per registered case and fixed controller, never one per participant. This rule applies only when **all relevant state resets between cases**. If inventory, learning, or another state persists, the unit is a complete ordered trajectory/block, with a fresh start per trajectory; per-case caching would be invalid. Scoring, controller execution and stock-path validation were not run in this gate. The controller identifier here names only a fictional placeholder, not a frozen production model.

## Results and checks

| Design receipt | Count |
|---|---:|
| Calibration cases | 3 (two from the same calibration lineage) |
| Common rehearsal cases | 4 (one per registered rehearsal lineage) |
| Matched scripted slot pairs | 4 |
| Distinct scripted slots | 8 |
| Scripted slot × case exposures | 32 |
| Distinct case × position combinations **per arm** | 16 |
| Distinct directed adjacent case pairs **per arm** | 12 |
| AI-only case replay slots, not executions | 4 |

The separate test oracle transposes each arm's order matrix and enumerates all possible directed pairs. The public CLI rejects lineage leakage, duplicate rehearsal lineages, missing exposure, reused slots, unequal arm order, position imbalance, first-order imbalance despite perfect position balance, AI replay omissions, duplication, participant-linked entries, controller drift, state carryover, unexpected field names (including outcome fields), duplicate JSON keys, and the wrong pin. This is a structural check of a fictional manifest, not detection of arbitrary information embedded in strings. No human data, outcome estimates, simulated treatment effects, FEMA labels, or FY2025 access; no change to the delivered supervisor-review package.

## Reproduce

From this directory with standard-library Python 3.10+:

```sh
python3 case_bank.py fictional_register.json --digest 1af7953592412cbe9ca5ada6b007bedad7c9c835d19d0583066e8e27f00950ea
python3 -m unittest -v test_case_bank.py
```

Next gates: approved case catalog and true lineage, pinned controller/configuration and scorer, actual reset evidence or separate trajectory-level registration, study power/analysis and ethics/supervisor clearance. Nothing here clears recruitment.

Independent root verification: `node verify_independent.mjs | cmp - INDEPENDENT_VERIFICATION.txt`. See [design check](INDEPENDENT_CHECK.md).
