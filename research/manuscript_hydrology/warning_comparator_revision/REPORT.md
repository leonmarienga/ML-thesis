# Warning, Obligation and Comparator Evidence: integrated source update

This is a separate, reproducible working successor to the [sealed 80-page supervisor-review release](../assessment_support_revision/release/REPORT.md). Update 3.30 supplies a paired catastrophic-tail error formulation for missing labels and sets matching rules for warning clocks and allocation decisions. Update 4.30 and Table T32 summarize five newly checked studies. Sections 5.23 and 6.4 carry their limits into interpretation and the next validation plan. The [evidence map](EVIDENCE.tsv) pins the exact five reports by commit and Git blob.

Two clean source builds agree at SHA-256 `b17b51b73aa99dda8a31d016edc07ab27fb9acb2039c12580ac691cdf64ea3ab` (311,979 bytes). The independent Pandoc check verified 630 inherited blocks byte-equivalent as parsed JSON values and the inherited table-index block unchanged apart from the appended T32 item; all six chapters, all eleven figures, and all previous tables and math are preserved. Tables increase from 42 to 43 and math nodes from 46 to 52. All five pinned result links appear in the added table. Modified parent and modified source evidence each fail before output. HTML compilation with embedded local figure assets emitted no warnings. This source test does not certify Word/PDF pagination, browser navigation or a newly rendered release.

## Reproduce

Use the exact extracted sealed source `assessment-support/Manuscript_Source.md`. Place the report files named in `EVIDENCE.tsv` under a staging directory as `<key>.md`; the script checks their bytes before integration. Run at this directory:

```sh
python -I integrate.py "$RELEASE/assessment-support/Manuscript_Source.md" evidence t32.md
pandoc -f markdown -t json "$RELEASE/assessment-support/Manuscript_Source.md" -o old.json
pandoc -f markdown -t json t32.md -o new.json
python -I verify.py old.json new.json | cmp VERIFICATION.txt -
pandoc --standalone --embed-resources --mathml \
  --resource-path="$RELEASE/evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Warning, Obligation and Comparator Evidence | Thesis review draft' \
  -f markdown -t html5 t32.md -o preview.html
```

No late-running draft changed the file already sealed for delivery. No funding targets, original receipt logs, promoted models, real-participant results or field-effect claims were added. Frozen Track A, the 143 FY2025 outcome embargo, and the fixed supervisor branch remain unchanged.
