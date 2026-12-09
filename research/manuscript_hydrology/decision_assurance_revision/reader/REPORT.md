# Decision Assurance Revision: verified offline reader

The [integrated manuscript source](../REPORT.md) now has a separately checked, self-contained HTML reader. Two builds matched byte-for-byte at SHA-256 `3f8369fcf3649608a192eb0bde3135509c8d21c742dc5f4f5fdf4dd57c39cc37`. This does not alter the earlier sealed 69-page package. It is a reading copy, not the Word/PDF proof, institutional submission or an operating dispatch application.

A separate parsed-document check preserves all 35 inherited tables, 11 embedded figures, 132 MathML nodes and all prior links. There are 36 tables after the addition; Table T25 has eight rows and nine exact outbound evidence links. All 32 internal links resolve to 30 distinct targets. Three Chromium viewports (1180, 390, 320 px) decoded every figure and loaded without page overflow, script errors or attempted HTTP requests. At phone widths the T25 comparison scrolls by keyboard while maintaining usable column widths; at desktop width no table scroll is needed. Keyboard navigation reached Appendix V. These are targeted checks, not a general accessibility certification. Five negative controls (wrong Markdown, wrong prior builder, one changed number, one unresolved anchor, one automatic remote asset) were rejected.

## Rebuild both HTML editions

Stage the previously verified manuscript source as `parent.md` (SHA-256 `be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910`) and the [new source](../REPORT.md) as `integrated.md`. Stage the seven exact Python sources from [PARENT_BUILDER.tsv](PARENT_BUILDER.tsv) at research commit `681ef9cb8c15b6e5446e67dc6d65b3d418bdd0f7` after checking their Git blob IDs. Keep `resources.json` beside the builder (SHA-256 `404cf35c7ca3a84d4e157b9f6a5f81e9bfb9370ecb9e0c46964f7ac8c80093d6`). The asset root contains the full repository-relative figure paths at `figure_commit` in the manifest. The original files can be reused from an intact older reviewer archive under its evidence directory; each figure must match the Git digest.

```sh
python -B -I -S route.py scope.py 1.py
python -B -I -S synthesis.py 1.py 2.py
python -B -I -S clock.py 2.py 3.py
python -B -I -S sampling.py 3.py 4.py
python -B -I -S fixture.py 4.py 5.py
python -B -I -S threshold.py 5.py parent_builder.py
python -B -I -S adapt.py parent_builder.py new_builder.py
python -B -I -S parent_builder.py parent.md "$ASSET_ROOT" resources.json parent.html
python -B -I -S new_builder.py integrated.md "$ASSET_ROOT" resources.json reader.html
python -B verify.py parent.html reader.html ../RECEIPTS.tsv | cmp - CONTENT.json
python -B mutate.py parent.html reader.html ../RECEIPTS.tsv integrated.md resources.json | cmp - MUTATIONS.json
CHROMIUM_PATH=/path/to/chromium node browser.cjs "$(realpath reader.html)"
```

The rebuilt parent independently matched the delivered HTML SHA-256 `b0303fa4253c9eb35512f08f3c0a666d1b3f23d4b71c8fcb48b3f6df1cd08fb6` without downloading that release archive. The scoped checks used Pandoc 3.1.11.1, Python/lxml, Playwright Core and Chromium 158.0.8127.0. The browser does not open the outbound source links during offline testing. No embargoed outcome, human response or new model fitting was used.
