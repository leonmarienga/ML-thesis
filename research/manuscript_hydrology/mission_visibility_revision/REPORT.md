# Decision-time mission counts: integrated manuscript source

This separately versioned update integrates the Ian and Helene documentary checks and two exact fictional experiments into Chapters 3–6 of the sealed six-chapter [Evidence Units and Validation](../evidence_units_revision/release/REPORT.md) manuscript. It adds a comparison protocol, Table T30, a distinction between feature visibility and outcome verification, and a scoped conclusion. Existing chapters, equations, illustrations, and conclusions remain in place. The additions include no new authentic funding outcome, model fit, policy promotion or participant result.

Run from a clean extraction of the exact predecessor archive (SHA-256 `a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2`). Set `R` to the archive root and use the repository directory containing this report:

```sh
python -I -B integrate.py "$R/evidence-units/Manuscript_Source.md" revised.md
pandoc --standalone --embed-resources --mathml \
  --resource-path="$R/evidence/research/followup_20261128/manuscript_integrated_arrival/edition" \
  --metadata 'title=Decision-time mission visibility | Thesis review draft' \
  -f markdown -t html5 revised.md -o preview.html
```

Two integrations matched byte for byte (296,036 bytes; SHA-256 `861a7671f8141bd4c5d1ca2a6f1f2d71ce6e01f6fd3926a9e2bfb4ec26f85262`). A one-byte source alteration was rejected without writing an output. The prose outside the four insertions matched the base byte for byte. Pandoc retained all six chapter headings, 11 figures and the same math nodes; Table T30 added one parsed table. The preview embedded nine inline SVGs and two PNGs with no render warnings. Inherited offline navigation is a separate test, not covered by this render.

**Status:** integrated source drafted and tested. Native Word/PDF, the notebook and the sealed predecessor archive were not regenerated. This update is not a new supervisor delivery. Track A and all reserved FY2025 outcomes are untouched.
