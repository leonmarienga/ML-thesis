# T38 thesis source supplement: incomplete outcomes and paired interval coverage

Adds seven paragraphs, including the revision note, to six-chapter T37. The text links the Harvey accounting audit, the paired episode coverage protocol and result, and the offline Joplin snapshot check. Harvey reconciles public figures by accounting vintage without supplying a comparable signed target or bound. The paired comparison narrows logically possible differences on a fixed fictional roster without resolving the ranking or estimating population coverage. The Joplin companion distinguishes retrospective endpoints and issued records from recipient receipt. This is a source-only revision, not a new review ZIP, Word document or PDF.

## Rebuild from the exact predecessor

Use the [T37 source](https://github.com/leonmarienga/ML-thesis/blob/707d4530f61f3f9408592845029421507d0706a6/research/manuscript_hydrology/synthetic_runoff_revision/Manuscript_Source.md), SHA-256 `aae6d5acc93b4f07ba1df2391d8e122b1840ab9fa00ad08fce40b1f7a65b53f0`. Set `RESOURCES` to the edition directory containing the integrated figure assets, `evidence/research/followup_20261128/manuscript_integrated_arrival/edition` in the sealed T33 ZIP.

```sh
sha256sum -c SHA256SUMS
python -I -B apply.py "$BASE" /tmp/t38-source.md
cmp /tmp/t38-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t38-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t38-new.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Incomplete outcomes | Thesis source' -f markdown -t html5 "$BASE" -o /tmp/t38-base.html
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Incomplete outcomes | Thesis source' -f markdown -t html5 Manuscript_Source.md -o /tmp/t38-new.html
python -I -B verify.py /tmp/t38-base.json /tmp/t38-new.json /tmp/t38-base.html /tmp/t38-new.html
```

Two independent constructions using Python 3 and Pandoc 3.1.11.1 matched byte for byte. The predecessor was recovered from Git and checked by blob ID and SHA-256. All 688 original document blocks and chapter headings were retained, the same staged 11 figures rendered in both versions, and four exact evidence links and the reported metrics were checked. A one-byte predecessor change was refused. The sealed supervisor-review package, frozen Track A and FY2025 outcome embargo were not changed.
