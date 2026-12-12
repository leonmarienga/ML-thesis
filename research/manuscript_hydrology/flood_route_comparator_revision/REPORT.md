# Flood routing, facility siting and shipment evidence: T34 manuscript source revision

The [integrated six-chapter source](Manuscript_Source.md) now positions the allocation work against two verified precedents: [Kountouri et al.](https://link.springer.com/article/10.1007/s40710-026-00818-1) on flood-model-informed shelter and evacuation planning in Cyprus, and [Alabbad et al.](https://link.springer.com/article/10.1007/s44212-024-00040-0) on network accessibility and emergency facility siting in Iowa. This avoids claiming novelty for flood maps with routing or for facility location alone. The distinct evaluation compares finite-stock deliveries when vehicle eligibility, reported access and completed service differ. The [source audit](SOURCE_AUDIT.tsv) records what each paper supports and what it does not.

Chapter 2 compares objectives and evidence. Section 5.12 relates those differences to the later fictional two-truck sequencing example, with its negative held-closure result and its retained on-time deliveries after a blocked return. The two references were verified against publisher metadata and inserted in alphabetical order. This is an additive editorial revision; no results table, equation, model, or original figure was changed. Nothing here validates real route access or aid receipt. No new PDF or Word edition was exported; this source preview does not replace the sealed 84-page supervisor-review package or either frozen branch.

## Reproduce

Use the exact T33 `record-range/Manuscript_Source.md` from the sealed review archive (SHA-256 `fb1ff81d98faa02d0b5ae0193823062a1725c835b51f4a63fe16bbcb5c0ae474`). Set `BASE` to that file and `RESOURCES` to the extracted archive's `evidence/research/followup_20261128/manuscript_integrated_arrival/edition` folder. With Python 3 and Pandoc 3.1.11.1:

```sh
sha256sum -c SHA256SUMS
python3 -I -B apply_revision.py "$BASE" /tmp/t34-source.md
cmp /tmp/t34-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t34-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t34.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Flood routing and shipment evidence | Thesis source revision' \
  -f markdown -t html5 Manuscript_Source.md -o /tmp/t34-preview.html
python3 -I -B verify_revision.py /tmp/t34-base.json /tmp/t34.json /tmp/t34-preview.html | cmp VERIFICATION.txt -
```

Two source assemblies were identical; a one-byte predecessor mutation was refused. The standalone local preview passed citation-link and figure checks. The document-tree comparison retained 657 original blocks and located all eight new paragraphs. This verifies editorial integrity and local rendering, not prediction, training or field evidence.
