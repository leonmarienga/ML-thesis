# T37 manuscript source supplement: controlled synthetic runoff

This revision preserves the six-chapter T36 source and adds sections 3.32 and 4.32, with interpretation in §5.1 and a field-validation boundary in §6.5. It records three completed RQ2 experiments, including the linear model’s unfavorable slow-geometry comparison and storage failure. These cases do not add observations to the FEMA cohort or change any funding or allocation result.

- [Equal-depth storm fixture](https://github.com/leonmarienga/ML-thesis/blob/858cf6dedd3d5d45faf98b93b2b8fc8d2b8e0af5/research/synthetic/swmm_storm_shape/REPORT.md): simulated peaks differ despite identical rainfall depths, including pairs with the same maximum intensity.
- [Train-only memory transfer](https://github.com/leonmarienga/ML-thesis/blob/20b3a56191269e6ea1c1a9020035ef8f6b5f9126/research/synthetic/swmm_memory_transfer/REPORT.md): geometry scaling improves pooled peak error under joint synthetic holdout, without reproducing remaining water on the slow geometry.
- [Nonlinear recession](https://github.com/leonmarienga/ML-thesis/blob/12c188d1b62886560c1737517622732699825175/research/synthetic/swmm_nonlinear_recession/REPORT.md): the no-fit reduction matches SWMM much more closely on 18 new fictional cases, but uses the same overland-flow law. This is numerical and implementation verification, not independent validation of field hydrology.

## Reproduce this source update

Use the exact [T36 source](https://github.com/leonmarienga/ML-thesis/blob/ef709a7df421e1227705f2403face0ce3819b7e5/research/manuscript_hydrology/bellinge_observation_revision/Manuscript_Source.md), SHA-256 `f59fc775c3578e9d65d552d0a279c1e638d99379010cc2bfbde3610a8e957cff`. Set `RESOURCES` to the T33 package’s `evidence/research/followup_20261128/manuscript_integrated_arrival/edition` directory.

```sh
sha256sum -c SHA256SUMS
python -I -B apply.py "$BASE" /tmp/t37-source.md
cmp /tmp/t37-source.md Manuscript_Source.md
pandoc -f markdown -t json "$BASE" -o /tmp/t37-base.json
pandoc -f markdown -t json Manuscript_Source.md -o /tmp/t37-new.json
pandoc --standalone --embed-resources --mathml --resource-path="$RESOURCES" \
  --metadata 'title=Controlled synthetic runoff | Thesis source' -f markdown -t html5 \
  Manuscript_Source.md -o /tmp/t37-preview.html
python -I -B verify.py /tmp/t37-base.json /tmp/t37-new.json /tmp/t37-preview.html
```

Verified with Python 3 and Pandoc 3.1.11.1. All 677 predecessor blocks retain their exact structure and order. The two new sections and nine paragraphs preserve all six chapter headings and 11 embedded figures. Two deterministic source and standalone HTML builds matched. A one-byte predecessor change was rejected. This revision does not replace the sealed 84-page Word/PDF review package. Frozen Track A and the FY2025 embargo are unchanged.
