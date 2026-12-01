# Process and implementation revision: source verification

**Status:** separately versioned six-chapter manuscript source, not a new formatted release or a submission-ready archive. The December 1 44-page supervisor-review ZIP remains unchanged. No data/model reruns were needed to integrate these previously verified receipts.

The revision adds Appendix M and two generated tables, incorporates the new methods, results, limitations and conclusion, and adds a prospective-study note on comparable second looks and session-level analysis. It preserves 11 existing figures, the entire Appendix L and frozen Track A's historical interpretation. There are no FY2025 labels or participant outcomes. The current viewer and notebook do not contain these new studies.

| Binding | Exact source |
| --- | --- |
| Base manuscript | [Decision Evidence Revision](https://github.com/leonmarienga/ML-thesis/blob/ffea9a356343808d2180a6621a0980eb383c86c9/research/followup_20261128/manuscript_integrated_arrival/edition/THESIS_DECISION_EVIDENCE_REVISION.md) |
| M1: Desmond | [verified summary](https://github.com/leonmarienga/ML-thesis/blob/2266ea9649b569eb254777deb1586a063c9fdb0b/research/followup_20261128/camels_desmond_diagnostic/summary.json) |
| M2 and prior transfer | [mechanism/constraint summary](https://github.com/leonmarienga/ML-thesis/blob/bddffe63ea8f88f1dafa83cbf24d04141c1dbb59/research/synthetic/reservoir_constrained/summary.json), [prior transfer](https://github.com/leonmarienga/ML-thesis/blob/0d2379f61c259564746295a8cacc77c998c8b1b1/research/synthetic/reservoir_transfer/summary.json) |
| Salima: decisions and outcomes | [exact arithmetic and typed evidence receipt](https://github.com/leonmarienga/ML-thesis/blob/4e905b176af0ee70b5a80dd7312d8478d8751d22/research/followup_20261128/malawi_salima_trigger/receipt.json) |

Run `python -I -S integrate.py BASE DESMOND TRANSFER CONSTRAINED SALIMA NEW_SIBLING`. Use paths to the above files in table order (transfer before constrained). The script checks SHA-256 of all five inputs and refuses to overwrite existing files. The generated sibling is `research/followup_20261128/manuscript_integrated_arrival/edition/THESIS_PROCESS_IMPLEMENTATION_REVISION.md`, SHA-256 `18baae42d4de22884c5f1105993ee112642894dddc514f309feb70814d1a9a36`.

A second build in a fresh directory matched exactly; a modified base failed before output. Pandoc HTML preview contains six chapters, 13 appendices, 24 distinct embedded table elements (22 before), 11 image references, the same 18 HTML MathML elements under that converter, and preserves all 130 previously distinct link targets. The new table-of-contents entry resolves to the new appendix. This structural check is not a new typesetting, visual QA, clean reinstall, or test of all external links. Next format only as a separate edition after deciding scope, and update the portable reproduction map to point to the distinct artifacts.
