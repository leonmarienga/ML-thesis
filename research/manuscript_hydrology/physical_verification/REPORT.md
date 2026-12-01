# Physical Verification Revision: six-chapter manuscript source

**Status:** drafted, integrated, generated twice with byte-identical output, rendered to a standalone HTML preview, and structurally checked. This is a separately versioned Markdown manuscript, not a replacement for the verified 47-page Word/PDF review archive. No Word/PDF release, user handoff, revised notebook or institutional submission was performed by this change.

The new Appendix N and Table N1 bring the same-terrain FV1 comparison, the Carlisle warning and footprint evidence, and the Beryl admission failure into the methodology, results, discussion and conclusion. At the common saved wet threshold, the reduced model was 3 and 8 minutes later at two probes in one constructed benchmark; the independent solver is not truth. The warning archive does not establish individual receipt, the surveyed outline does not establish duration or depth, and the Beryl pairing was not scored. The revision contains no held FY2025 data and does not change the frozen historical benchmark or claim prospective model improvement.

The manuscript generated from the [versioned source patch](THESIS_PHYSICAL_VERIFICATION_REVISION.patch) or the receipt-driven builder retains all six chapters, 11 figures, all previous tables and equations, and all 147 parsed existing link instances. The new Table N1 brings the count to 25; the new contents link resolves to Appendix N. Eight new link instances include exact-version research artifacts. The core equations in the rendered Word edition were not recounted here: the Pandoc structural audit counts 15 Markdown math nodes, which is a different convention. See [structural checks](checks.json).

## Rebuild

Use the following five inputs (the generator checks SHA-256 before reading them):
1. [Process and Implementation manuscript source](https://github.com/leonmarienga/ML-thesis/blob/5c6027281197494e14df221cea834dff7e7b9eb8/research/followup_20261128/manuscript_integrated_arrival/edition/THESIS_PROCESS_IMPLEMENTATION_REVISION.md).
2. [FV1 controlled comparison receipt](https://github.com/leonmarienga/ML-thesis/blob/e4be4bf45f1909521aea2c1b4445c5a237863cde/research/synthetic/ea_test1_comparator/comparison.json).
3. [Desmond issue/contact receipt](https://github.com/leonmarienga/ML-thesis/blob/4823cd1264f2387d1d664bcacfaa58090c75ccf6/research/followup_20261128/desmond_warning_clock/receipt.json).
4. [Carlisle footprint receipt](https://github.com/leonmarienga/ML-thesis/blob/eead3380b4070affc5b0f068523de8f1959c3546/research/followup_20261128/carlisle_flood_outline/receipt.json).
5. [Beryl admission receipt](https://github.com/leonmarienga/ML-thesis/blob/79ba34d4b754660206c6aece8a4a57bdf2414639/research/followup_20261128/beryl_native/checks.json).

Run `python -I -B integrate.py BASE HYDRAULIC WARNING OUTLINE BERYL NEW_SIBLING.md`. The new file must be beside the baseline to preserve relative artwork resolution. Use Pandoc from that directory, with `--from markdown --to html5 --mathml --standalone --embed-resources` for the preview and `--from markdown --to json` to render both editions to AST JSON. Then `python -I -B check.py BASE_AST NEW_AST NEW_SIBLING.md` regenerates the structural receipt. This is source-level validation and does not imply the released archive's notebooks have been expanded or full models re-trained.

The exact unified patch is a second source representation. Verify the baseline using its pin in the builder, then apply the patch without modifying the baseline: `patch --fuzz=0 -o NEW_SIBLING.md BASE THESIS_PHYSICAL_VERIFICATION_REVISION.patch`. Applying it in a fresh directory reproduced the generated Markdown byte for byte. The complete output is 174,051 bytes, SHA-256 `2105aa1e75315b25ce40bf1f92a771baabd9b464f509fdae4edb55ab33959615`.
