# T42 thesis source: six-band motivation and the historical forest

This revision brings the independently replayed historical forest into the methods, results, discussion and conclusion. Table T42 reports support and exact routing recall per band. The source distinguishes a precise band match, a threshold alert and a dollar estimate; it makes clear why six reporting bands are useful without claiming that six separately fitted dollar estimators are superior. It keeps the 81.91% historical forest, 64.10% screened 72-hour proxy, and 91.01% historical reconstruction separate. No result was promoted to verified early forecasting.

The [exact T41 source](https://github.com/leonmarienga/ML-thesis/blob/694fbcd23ac50d76c228492d9456b088bca401b9/research/manuscript_hydrology/measurement_support_revision/Manuscript_Source.md) is the required predecessor. Set `RESOURCES` to the figure directory (`evidence/research/followup_20261128/manuscript_integrated_arrival/edition` in the sealed T33 bundle). Use Pandoc 3.1.11.1 and Python 3:

```sh
set -eu
sha256sum -c SHA256SUMS
temp=$(mktemp -d)
python -I -B apply.py "$BASE" "$temp/t42.md"
cmp "$temp/t42.md" Manuscript_Source.md
for role in base t42; do
  source="$BASE"
  if [ "$role" = t42 ]; then source="$temp/t42.md"; fi
  pandoc -f markdown -t json "$source" -o "$temp/$role.json"
  pandoc -f markdown -t html5 --standalone --embed-resources --mathml \
    --resource-path="$RESOURCES" --metadata 'title=Historical funding bands and rare-event limits' \
    "$source" -o "$temp/$role.html"
done
python -I -B verify.py "$temp/base.json" "$temp/t42.json" "$temp/base.html" "$temp/t42.html"
```

The table support and diagonal counts were reconciled to the freshly replayed confusion matrix before check-in. Two Markdown, AST and embedded HTML builds matched; a one-byte predecessor mutation was refused. The frozen benchmark, 143-case FY2025 embargo and delivered Word/PDF review edition remain unchanged. T42 is a source revision, not a native release or submission.
