# Record Identity and Measurement Range: integrated six-chapter source

This working successor to [T32](../warning_comparator_revision/REPORT.md) adds the methodology in 3.31, result table T33 in 4.31, discussion in 5.24 and validation priorities in 6.5. The five pinned reports cover original DR-1604 action forms, GAO receipt evidence, USAID/FEMA claim alignment, the fictional tabletop restart test and the fictional instrument-range test. The three Katrina evidence paths concern overlapping operations. No new target labels, field effectiveness, deployed application or approved human results are claimed.

The separately verified 80-page author copy remains unchanged and is still the last rendered release. This is an integrated source revision, not formal filing or evidence of supervisor approval.

## Reproduce and verify

Rebuild the pinned T32 Markdown from the sealed T31 source using its linked recipe. Materialize the five exact GitHub report texts in [EVIDENCE.tsv](EVIDENCE.tsv) under a new evidence directory as `<key>.md`, preserving final newlines.

```sh
python -I integrate.py t32.md evidence t33.md
pandoc -f markdown -t json t32.md -o before.json
pandoc -f markdown -t json t33.md -o after.json
python -I verify.py before.json after.json | cmp VERIFICATION.txt -
pandoc --standalone --embed-resources --mathml \
  --resource-path="$RELEASE/evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Record Identity and Measurement Range | Thesis review draft' \
  -f markdown -t html5 t33.md -o preview.html
```

Source SHA-256 `fb1ff81d98faa02d0b5ae0193823062a1725c835b51f4a63fe16bbcb5c0ae474`, 319,371 bytes, matched a build in a second directory. Pandoc preserved 644 inherited blocks plus the old index entries, all six chapters and all 11 figure objects. Tables 43→44; math nodes 52→56. All five evidence links appear in T33. The HTML build embedded nine inline SVGs and two PNGs without warnings. Corrupt parent and report controls each refused the build before writing a source. Word/PDF pagination, interactive browser checks and a new clean executed production notebook are not part of this checkpoint. No changes to frozen Track A or the FY2025 embargo.
