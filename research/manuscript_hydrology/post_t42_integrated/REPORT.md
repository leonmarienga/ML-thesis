# Next six-chapter source: post-T42 integration

This is an integrated manuscript source revision, separate from the sealed 92-page Word/PDF review package. Sections 3.35, 4.36, 5.26 and 6.6 incorporate verified source limits, runoff stress tests and the route evidence panel. Table T43 is intentionally separate from the funding benchmark. None of the new text promotes a model, provides a field or participant result, or changes any evidence already promised for submission.

For exact regeneration, retrieve the [T42 source](https://github.com/leonmarienga/ML-thesis/blob/61bf86e5b4859fb9627f4e594aa468396de6403c/research/manuscript_hydrology/six_band_defense_revision/Manuscript_Source.md) as `base.md` and the [pinned chapter inserts](https://github.com/leonmarienga/ML-thesis/blob/7d4bacda6451450cadd34e68db5e9a622fc203ee/research/manuscript_hydrology/post_t42_20261214/CHAPTER_INSERTS.md) as `inserts.md`. Set RESOURCES to the original figure directory (`evidence/research/followup_20261128/manuscript_integrated_arrival/edition` in the sealed T33 package). With Python 3.12 and Pandoc 3.1.11.1:

```sh
python -BI integrate.py base.md inserts.md regenerated.md
cmp regenerated.md Manuscript_Source.md
pandoc -f markdown -t json base.md -o base.json
pandoc -f markdown -t json regenerated.md -o updated.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata title=Thesis -f markdown -t html5 regenerated.md -o proof.html
python -BI verify.py | cmp - VERIFICATION.json
```

All 729 predecessor AST blocks retained in order; 16 blocks added. The locally rendered HTML proof includes 11 embedded figures and 69 MathML elements. Two sources and two proof builds matched byte-for-byte. Altered predecessor refused. These checks are structural, not a new native Word/PDF or visual reading-scale acceptance. The native edition still needs updated contents/table list, navigation, rendered pages and full package checks. The [post-T42 staging receipt](https://github.com/leonmarienga/ML-thesis/blob/61bf86e5b4859fb9627f4e594aa468396de6403c/research/manuscript_hydrology/post_t42_stage/REPORT.md) separately records verification of the supplement calculations and browser panel. Nothing was sent to the supervisor or university; frozen Track A and the FY2025 embargo remain intact.
