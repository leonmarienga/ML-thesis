# Offline thesis archive reproduction notebook

[Executed notebook](Thesis_Archive_Reproduction.executed.ipynb) · [Unexecuted notebook](Thesis_Archive_Reproduction.ipynb)

This notebook expands **study coverage**, not the number of cells in the previously delivered funding-only notebook. Its four code cells check 61 exact inputs and bootstrap files, reproduce selected archived funding computations, recompute the Saint Helena streamflow findings (Table T21), and independently count recorded false and missed dispatch slots in the fictional road-notice grid. The notebooks and source scripts are additive artifacts; neither delivered ZIP nor the fixed supervisor copy changes.

## Stage only the evidence on the allowlist

Use a separate, read-only evidence directory with repository-relative paths. It need not be a Git checkout.

| Files | Source |
| --- | --- |
| `research/funding_rl/funding_review_artifact_sha256.json` and `research/funding_rl/verify_funding_edition.py` | [Formatted review checkpoint](https://github.com/leonmarienga/ML-thesis/tree/6b182cffe2794aa43b0dd32777aa805cd7e61c93/research/funding_rl) |
| The exact 56 paths in the funding catalog | [Pinned funding artifact checkpoint](https://github.com/leonmarienga/ML-thesis/tree/70251840d013e727eade37baab91e3709b714928); preserve the relative paths and match every catalog digest |
| `research/streamflow_vintage/cnrfc_napa_cohort/verified-samples.json` | [Saint Helena scored ledger](https://github.com/leonmarienga/ML-thesis/blob/0b554b6d84f66f96eed4c82efb5727e1aea03094/research/streamflow_vintage/cnrfc_napa_cohort/verified-samples.json) |
| `research/notice_vintage_grid/ledger.csv.gz`, `research/notice_vintage_grid/summary.json` | [Fictional road-notice grid](https://github.com/leonmarienga/ML-thesis/tree/c6a1a9541bd6a23b77581a7ff7e76953c2051834/research/notice_vintage_grid) |

## Run

With Python 3.12 and the pinned environment (tested on Python 3.12.14), prepare a virtual environment with `python -m pip install -c observed-python312.constraints ipykernel nbformat` or install those versions from a trusted local wheel source. After that, execution calls no remote service:

```bash
python -I build_notebook.py /tmp/Thesis_Archive_Rebuilt.ipynb
cmp Thesis_Archive_Reproduction.ipynb /tmp/Thesis_Archive_Rebuilt.ipynb
python -I -Xfrozen_modules=off run_notebook.py Thesis_Archive_Reproduction.ipynb \
  "/path/to/staged evidence" /tmp/Thesis_Archive_Executed.ipynb
cmp Thesis_Archive_Reproduction.executed.ipynb /tmp/Thesis_Archive_Executed.ipynb
```

Use fresh output filenames. Manual notebook execution can use `ML_THESIS_EVIDENCE` in the kernel environment.

## Verification and limits

Two fresh isolated Python processes with fresh temporary working directories, clean stderr and separately staged evidence produced byte-identical notebook output using in-process Jupyter kernels. An altered notice ledger and a missing Saint Helena ledger each failed the initial evidence gate and produced no output notebook. Separate Jupyter subprocesses over TCP and IPC could not start in the managed environment (ZeroMQ permission errors); no full Jupyter server session was verified.

This is an offline **archive replay**. It does not reacquire forecast inputs, retrain a model, rerun the logistics optimizer, verify the complete web app, establish independent validity, or resolve institutional submission requirements. No reserved FEMA outcomes or actual participant records were read. The six-hour span tally does not calibrate a forecast, and the fictional dispatch results do not demonstrate humanitarian effectiveness.
