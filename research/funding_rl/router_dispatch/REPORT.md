# Archived FY2022 funding-router dispatch check

The NumPy CPU-feature mask that recovered the earlier Batch 5 and Batch 11 records does **not** reopen the separate archived nested-router transfer gate. We evaluated only the archived logistic specification (parameter 5) in the failing FY2022 fold, with the same 52 held cases, exact archived roster, masked held outcomes and unchanged 1e-12 probability tolerance. The source and inputs use the archived-router pins. Routing decisions were identical in the four checks, but none passed probability parity.

| BLAS target | NumPy mask | Maximum absolute probability difference | Argmax changes |
| --- | --- | ---: | ---: |
| Host default (SkylakeX) | Off | 1.1870227023536017e-12 | 0 |
| Host default (SkylakeX) | On | 1.1870227023536017e-12 | 0 |
| Haswell | Off | 1.841304886340822e-12 | 0 |
| Haswell | On | 1.841304886340822e-12 | 0 |

The mask changes the exact output bytes but not the maximum residual here. Do not infer that BLAS explains the underlying archive difference from these host-specific contrasts. Do not weaken the [locked full six-fold gate](../NESTED_ROUTER_PROTOCOL.md). No additional model selection, OOF fits or controller evaluation was launched, and the existing static controller findings are unchanged. No FY2025 outcomes were read.

Replay with the source and input preparation documented in [the earlier gate report](../NESTED_ROUTER_GATE.md). Run `router_dispatch/check_2022.py` from the directory with the pinned `baseline.py`, `oof.py`, `diagnose_nested.py`, and `pins/`, adding that directory and the locked packages to `PYTHONPATH`. Set BLAS and OpenMP thread counts to one. Repeat with `OPENBLAS_CORETYPE` unset and set to `Haswell`, each with `NPY_DISABLE_CPU_FEATURES` unset and set to `X86_V4,AVX512_ICL,AVX512_SPR`. Exact process and probability checks are recorded in the attached JSON receipts.
