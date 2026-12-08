# Rebuild the chapter-ready supervisor-review supplement

`REVIEW_SUPPLEMENT.md` is a separate source supplement for Chapters 3–6, not a new Word or PDF edition. The signed-off source of a future combined edition must be the exact prior Markdown with SHA-256 `be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910`. The 69-page sealed ZIP was not rewritten. This working copy can be rendered standalone:

    pandoc -f markdown -t html5 -s --metadata pagetitle="Evidence and decision boundaries" REVIEW_SUPPLEMENT.md -o supplement.html

The source parsed as five headings (title and four chapter destinations), a single eight-row evidence table and nine exact GitHub commit links. All nine linked reports resolved and the listed key values were checked in the corresponding report. The tested revision does not alter data, the released notebook or the historical benchmark. A future combined edition must validate pagination, figure and table inventories, reference numbering and the full package's clean-run reproduction before distribution.
