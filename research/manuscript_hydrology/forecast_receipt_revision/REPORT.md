# T39 thesis source supplement: forecast support and paired receipts

This version retains all six chapters of T38 and adds two subsections and eight paragraphs. It incorporates the Helene forecast-window and raw-text clock results, Tampa Bay datum gate and paired simulated receipt audit. The results chapter keeps conflicting clocks separate, leaves water-level scoring blocked, and distinguishes a narrower least-zone contrast from evidence of a strict winner. The sealed 84-page T33 package is unchanged. This is not a new native review package or field validation.

Use the [exact T38 source](https://github.com/leonmarienga/ML-thesis/blob/82567ccc5824dc681a5dfe823e97a844cca0c334/research/manuscript_hydrology/shared_outcome_revision/Manuscript_Source.md) and set `RESOURCES` to the edition directory containing the integrated figure assets (`evidence/research/followup_20261128/manuscript_integrated_arrival/edition` in the sealed T33 ZIP). Reproduce with Python 3 and Pandoc 3.1.11.1:

```sh
sha256sum -c SHA256SUMS
python -I -B apply.py "$BASE" /tmp/t39-source.md
cmp /tmp/t39-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t39-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t39-new.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Forecast support and paired receipts | Thesis source' -f markdown -t html5 "$BASE" -o /tmp/t39-base.html
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Forecast support and paired receipts | Thesis source' -f markdown -t html5 Manuscript_Source.md -o /tmp/t39-new.html
python -I -B verify.py /tmp/t39-base.json /tmp/t39-new.json /tmp/t39-base.html /tmp/t39-new.html
```

Two independent builds matched source, HTML and the Pandoc document structure. The verifier checked all 695 prior blocks, identical embedded figures, chapter count and four pinned evidence links. A one-byte predecessor mutation was rejected. There is no new Word/PDF, funding or hazard-model promotion, human participation, or evidence about the 143 reserved FY2025 outcomes.
