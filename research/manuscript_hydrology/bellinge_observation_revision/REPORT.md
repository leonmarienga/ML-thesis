# T36 thesis source supplement: Bellinge observation and forecast evidence

This revision adds a source note, two methods paragraphs in §3.31, two results paragraphs in §4.31, a discussion paragraph in §5.1, and a concluding validation rule in §6.5. It distinguishes the look-ahead risk in cleaned inlet levels and historical KM2 rain processing from the correctly trailing but geographically remote Årslev measurements. It includes the calendar-ordered negative result, the fixed comparison population and the limits on what a verified numerical replay can support.

The primary rain model did not improve height-history error in either held year; ordinary persistence remained best on both complete samples. The new text does not imply live observation delivery, surface inundation, independent external confirmation, or an operational decision benefit.

## Build from the exact predecessor

Use the [T35 manuscript source](https://github.com/leonmarienga/ML-thesis/blob/138669c4ca608e2a6ec09a8658da4181df257858/research/manuscript_hydrology/obligation_recourse_clock_revision/Manuscript_Source.md), SHA-256 `b5c38e4db0ac07f46ce809f50a0dade7c54b6f4e6612abfb78607dc90f54eab0`. The image root `RESOURCES` is `evidence/research/followup_20261128/manuscript_integrated_arrival/edition` in the sealed T33 package.

```sh
sha256sum -c SHA256SUMS
python -I -B apply.py "$BASE" /tmp/t36-source.md
cmp /tmp/t36-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t36-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t36-new.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Bellinge source provenance | Thesis source' -f markdown -t html5 \
  Manuscript_Source.md -o /tmp/t36-preview.html
python -I -B verify.py /tmp/t36-base.json /tmp/t36-new.json /tmp/t36-preview.html
```

Python 3 and Pandoc 3.1.11.1 were used. All 670 previous Markdown document blocks and six chapter headings survive in order. The rendered HTML preview retains all 11 embedded figures and five new exact evidence links. Two independent builds agreed byte-for-byte and a changed predecessor was rejected. This is source-only: no PDF/Word release, change to the sealed 84-page review edition, Track A revision or FY2025 outcome use.
