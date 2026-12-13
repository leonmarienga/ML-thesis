# T33 reviewer acceptance: key claims agree across the delivered formats

This read-only check used the actual delivered 45,378,877-byte ZIP with SHA-256 `6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f`, not a rebuilt archive or a later source edition. Fourteen selected claims and limitations were identifiable in the current Markdown, editable Word, offline HTML and corresponding extracted PDF pages: **56 of 56 format checks**. The ZIP is unchanged. The [exact review map](../record_range_review_map/REVIEW_MAP.md) remains the entry for questions, figures and tables.

| Read first | Claim and its boundary |
| --- | --- |
| PDF pp. 8, 55 | 830/912 (91.01%) and $5.015M are historical; the rule eligibility used actual held obligations. The 143 reserved FY2025 outcomes remain unopened. Physical damage is not a Mission Assignment label. |
| PDF p. 26 | $32.179M routed vs $12.063M using held true bands is an oracle contrast, not an achievable improvement. |
| PDF p. 30 | Dollar intervals covered 281/308 overall and 0/9 at $50M or above. Review is not interval coverage; the text preserves the CQR correction to 7/9 rather than the older 6/9. |
| PDF pp. 56, 62 | The thesis does not claim authenticated operational forecast skill, independent catastrophic promotion, verified fulfillment from dispatch, or a measured human–AI effect. Separate synthetic stock trajectories do not constitute human results. |

Run `python3 -I -B check.py /path/to/exact.zip` using Poppler, then compare stdout with [CLAIM_RESULTS.json](CLAIM_RESULTS.json). The [query ledger](CHECKS.json) fixes the selected clauses. The checker reads only four named members and does not extract the surrounding archive. Two runs gave identical output; an altered ZIP was refused. An additional local read using PyMuPDF and lxml located all 14 claims at their reported PDF pages and in the HTML body. Visual spot checks on PDF pp. 55–56 found the paragraphs readable and the conclusions in sequence. An early HTML extraction had four false negatives from splitting HTML source lines; the final parser preserves semantic blocks instead. This is a targeted content/navigation check, not full document equivalence, a native Word visual test, 14 fresh model reproductions, or evidence of supervisor approval.
