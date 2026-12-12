# T35 thesis source supplement: obligation and route-receipt clocks

The six-chapter manuscript adds two results paragraphs to section 4.31, one discussion paragraph to section 5.12 and one conclusion paragraph to section 6.5. A source note identifies the supplement. The new passages use the pinned Maria and Maui action audits and the fictional single-turn routing comparison. They keep request, obligation, print and decision receipt separate; distinguish repeat snapshots from transaction increments; and report the negative route comparison alongside the two scenarios that improved. There is no new historical label, model promotion, field effect or participant claim.

## Reproduce from T34

Use the exact [T34 source](https://github.com/leonmarienga/ML-thesis/blob/8baea28610820220ac4fd1138531a7bd49c4ca5b/research/manuscript_hydrology/flood_route_comparator_revision/Manuscript_Source.md) (SHA-256 `d689325c3a8c0c94cea292f7cd605f31723e13e42653cbaa436d2214545e15df`). `RESOURCES` is the sealed T33 archive's `evidence/research/followup_20261128/manuscript_integrated_arrival/edition` directory. Python 3 and Pandoc 3.1.11.1:

```sh
sha256sum -c SHA256SUMS
python -I -B apply.py "$BASE" /tmp/t35-source.md
cmp /tmp/t35-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t35-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t35-new.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Obligation and route-receipt clocks | Thesis source' \
  -f markdown -t html5 Manuscript_Source.md -o /tmp/t35-preview.html
python -I -B verify.py /tmp/t35-base.json /tmp/t35-new.json /tmp/t35-preview.html
```

All 665 previous document blocks survived exactly in order, with five new paragraphs. The local standalone HTML retains six chapters, 11 embedded figures and the three permanent evidence links. Two builds were byte-identical and a one-byte wrong precursor was rejected. This is an integrated source revision only, not a new PDF/Word release. It does not replace the 84-page review archive, alter either frozen branch, or expose any FY2025 outcomes.
