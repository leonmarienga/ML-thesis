# Evidence Support and Oversight: separately versioned thesis source

Integrated the five checked post-T30 results into Chapters 3–6 of the exact [Decision-Time Mission Visibility revision](../mission_visibility_revision/REPORT.md). The methods add matched physical support, a district-versus-site formula, a portable audit criterion, and an assigned-arm contrast with missing finals. Table T31 distinguishes one authentic documentary comparison from fictional, software and identification results. The discussion and conclusion state what each can support. The five exact report and blob identities are in [the evidence map](EVIDENCE.tsv).

## Reproduce

From the extracted sealed [77-page predecessor archive](../evidence_units_revision/release/REPORT.md), let `R` be its root, `T30` the checked-out mission-visibility source directory at `96e737a94428cfe12e4780d82768df06c320edb9`, and run from the directory containing this report:

```sh
python -I -B "$T30/integrate.py" "$R/evidence-units/Manuscript_Source.md" t30.md
python -I -B integrate.py t30.md t31.md
pandoc -f markdown -t json t30.md > old.json
pandoc -f markdown -t json t31.md > new.json
python -I -B verify_structure.py old.json new.json
pandoc --standalone --embed-resources --mathml \
  --resource-path="$R/evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Evidence Support and Oversight | Thesis review draft' \
  -f markdown -t html5 t31.md -o preview.html
```

Two deterministic integrations produced source SHA-256 `0680e8759a00b4f9914db885abd3f12d1a096bff4400c3ec96e595af1798779a` (304,045 bytes). A one-byte altered source was rejected before output. The independent Pandoc block check matched all 618 inherited top-level blocks and all six chapter headings. The 11 figures were preserved; the 41 tables and 41 math nodes increased to 42 and 46. The HTML rendered without warnings. No browser navigation tests, native Word/PDF pagination proof or new notebook execution was made for T31.

This is an integrated, source-tested draft update. The sealed package already delivered for supervisor review is unchanged. No academic approval, institutional submission, participant effect, actual route delivery, model promotion, new funding validation or reserved outcome access.
