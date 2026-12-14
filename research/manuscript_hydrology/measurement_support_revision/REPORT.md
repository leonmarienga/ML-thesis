# T41 thesis source: measurement support, episode separation and reproducibility

This integrated source revision adds the observation-interval and quality checks, a conservative cross-fiscal-year episode link, the verified three-arm fictional dispatch trace, and the executed evidence companion. It distinguishes numerical step size from reporting cadence, a declaration date from physical episode membership, and a displayed simulated score from a participant or field result. The six chapters, original equations, figures, and prior prose remain intact. The fixed 84-page T33 Word/PDF package is unchanged; T41 is a separate manuscript source and HTML proof, not another native release.

Start from the [exact T40 source](https://github.com/leonmarienga/ML-thesis/blob/9699722597a492bb03709972d1f7322650ee672f/research/manuscript_hydrology/antecedent_state_revision/Manuscript_Source.md). Set `RESOURCES` to the matching integrated figure directory (`evidence/research/followup_20261128/manuscript_integrated_arrival/edition` inside the sealed T33 package). With Python 3 and Pandoc 3.1.11.1:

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
    --metadata 'title=Measurement, episodes and replay | Thesis source' \
    -f markdown -t html5 "$source" -o "$tmp/$role.html"
done
python -I -B verify.py "$tmp/base.json" "$tmp/revised.json" "$tmp/base.html" "$tmp/revised.html"
```

Two generated Markdown files, Pandoc ASTs and embedded HTML proofs matched byte for byte. The verifier preserved all 714 prior AST blocks in order and checked all 11 figures, all MathML, six chapters and the five exact added evidence links. Changing the predecessor by one byte was refused. No funded prediction was promoted and no authentic field fit, participant study, unembargoed funding label acquisition or thesis submission is implied.

Embedded HTML proof SHA-256: `445c6f28d8f6da94b570e056e5ed9349ce2fc70654ae09db99ec6b0fed3827db`.
