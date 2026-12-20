# Editable 108-page successor staged for layout review

The delivered 104-page review archive remains unchanged. A separate editable Word candidate and PDF incorporate twelve sections from the pinned clock/episode, transfer/assignment and comparison/case recipes. In the existing source, §6.9 had landed after the references. It now precedes §§6.10–6.11, before References, in both the Word document and corrected [Markdown](MANUSCRIPT.md). Exact inverse testing recovered the delivered Markdown with only the twelve additions removed. Source SHA-256: `41fdb967d2759e3d27fe30c9b91f4201bde9a0771dca17c1da47741733e21dc6`.

The Word build preserves all 1,292 inherited body nodes and adds 49 nodes including three tables, nine native equation nodes and twelve contents entries. The exported A4 PDF has 108 sequential folios, all twelve new contents destinations and twelve linked source URLs. Automated geometry checks cover every page; targeted contact-sheet inspection covered pages 2, 3, 30–32, 60–62, 73–74 and 78–79. Figure F6 and its caption remain together on p. 32. The new comparison/test table continues on p. 62 with the header repeated. This is not a full-resolution audit of every affected page. Some columns in the streamflow table are narrow; they should be checked for legibility at normal reading size. Refresh page locators, update the notebook/package scope, and complete release layout QA before delivery. No operational, participant or submission claim.

## Reproduction

Use the exact delivered ZIP (SHA-256 `36d3dc6819ee2d0b3c00774dbf3df97d55ac823041643ac5df0de07cee188a7d`), extracting only `manuscript/Manuscript_Source.md` and `manuscript/Paired_Support_Repaired.docx`. Save them by basename. Use the prior [pinned native patcher and verifier](https://github.com/leonmarienga/ML-thesis/tree/004ba875eae9baef7047984b886edc77d5991fe1/research/manuscript_hydrology/tail_flow_native) as `prior_integrate.py` and `prior_pdf.py`. Copy the `inserts.json` files from [clock/episode](../clock_and_episode_integration/inserts.json), [transfer/assignment](../transfer_and_mission_integration/inserts.json) and [comparison/case](../comparison_and_case_integration/inserts.json) as `clock.json`, `transfer.json`, and `case.json`.

```sh
python3 stage_adapter.py
cmp Candidate_Source.md MANUSCRIPT.md
python3 stage.py Paired_Support_Repaired.docx sections.json Comparison_Review_Candidate.docx > native.json
soffice -env:UserInstallation="file://$PWD/lo-profile" --headless --convert-to pdf --outdir "$PWD" Comparison_Review_Candidate.docx
python3 prior_pdf.py Comparison_Review_Candidate.pdf native.json > pdf.json
```

The returned receipts pin this render; Word/PDF byte digests can vary between runtimes. Staged native binaries are not a new delivered package. No source outcomes, model weights, frozen Track A or FY2025 records changed.
