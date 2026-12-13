# T40 thesis source: antecedent state and independent measurement support

This source revision incorporates two verified studies into the methodology, results, discussion and conclusion. The controlled SWMM study shows how identical probe rainfall can produce different modeled runoff after antecedent wetting. The Lucky Hills spatial and catalogue audit identifies possible field instruments without treating an incremental polygon, single sensor or catalogue date as verified catchment-wide measurement support. No field observations were admitted to a transfer score. The frozen funding benchmark, the reserved FY2025 outcomes and the delivered T33 Word/PDF package were not opened or changed by this integration.

Use the [exact T39 predecessor](https://github.com/leonmarienga/ML-thesis/blob/4e4b1cbc94ebf638f5c291d4697e5b8582c18648/research/manuscript_hydrology/forecast_receipt_revision/Manuscript_Source.md). Set `RESOURCES` to the edition directory with the original integrated figure assets (`evidence/research/followup_20261128/manuscript_integrated_arrival/edition` inside the sealed T33 bundle). From this directory, using Python 3 and Pandoc 3.1.11.1:

```sh
set -eu
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
python -I -B apply.py "$BASE" "$tmp/revised.md"
cmp "$tmp/revised.md" Manuscript_Source.md
for role in base revised; do
  source="$BASE"
  if [ "$role" = revised ]; then source="$tmp/revised.md"; fi
  pandoc -f markdown -t json "$source" -o "$tmp/$role.json"
  pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
    --metadata 'title=Antecedent state and field support | Thesis source' \
    -f markdown -t html5 "$source" -o "$tmp/$role.html"
done
python -I -B verify.py "$tmp/base.json" "$tmp/revised.json" "$tmp/base.html" "$tmp/revised.html"
```

Two builds produced identical source, Pandoc AST and standalone HTML; the predecessor with one extra byte was refused. The structural audit preserved all 705 predecessor blocks in order, matched all 11 embedded figures and all MathML, and verified six chapters and both evidence links. Three new headings and six paragraphs were added. The reference HTML SHA-256 is `214707b286fc1d6d093bfbd528ac81330e7d70ee8f8910e0fcf057914f0fb4c3` with the pinned resources and tested renderer. This is a separately versioned manuscript source, not a newly rendered native review package or a validation of field transfer.
