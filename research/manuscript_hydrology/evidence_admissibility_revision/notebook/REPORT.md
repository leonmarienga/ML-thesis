# Executed Jupyter notebook for thesis Table T28

The [Evidence Admissibility manuscript source](https://github.com/leonmarienga/ML-thesis/blob/5fcf1e6090a63a8bdb7b464ff4d6e2fdde1cbf37/research/manuscript_hydrology/evidence_admissibility_revision/REPORT.md) distinguishes three evidence types. The notebook replays its exact inputs without turning the authentic documentary audits into predictive labels or the fictional test into field evidence.

Six cells (1) hash-check six archived blobs, (2) verify Dadia image gaps and missing vector linkage, (3) recalculate 216 fictional scenario-by-horizon errors, (4) replay nine exact score rows and rankings, (5) reproduce Irma's scope, invalid funding-band substitution and dates, and (6) check T28's exact provenance links and interpretation boundaries. See [TRANSCRIPT.txt](TRANSCRIPT.txt). These are checks on archived extracts and the fictional model, not fresh acquisitions, rescored authentic polygons, statistical promotion, full model retraining, or prospective forecasts. No FY2025 or participant outcomes were opened.

## Clean replay

- [INPUTS.tsv](INPUTS.tsv) lists repository-relative path, source commit and Git blob SHA, without a header. Place those six exact files at those paths beneath an empty directory. They are already tracked at the named commits. Do not insert workbook exports or undocumented edits; a one-byte change in the Dadia file was rejected.
- Open [T28.ipynb](T28.ipynb) with its working directory at that root or beneath it and restart/run all. It uses standard-library Python only inside the cells.
- For a repeatable non-interactive execution, create and populate a fresh Python 3.12.16 venv, then run the wrapper from this recipe directory. The in-process Jupyter kernel avoids a server or listener. This is a native notebook execution using the Jupyter kernel API, even without an external socket. A sandbox network-interface discovery warning from Jupyter did not affect results.

```sh
python -m venv nb-env
nb-env/bin/python -m pip install -r requirements-execution.txt
python -I build.py T28.ipynb
bash replay.sh /path/to/exact/evidence-root new-output
```

Fresh installation of the pinned execution dependencies was verified; two fresh kernel processes, each with an empty evidence/settings root and only the six pinned inputs, produced byte-identical executed notebooks and transcripts. The standalone cell source under `python -I` produced the identical transcript. Output hashes and recipe pins are in [SHA256SUMS](SHA256SUMS). The existing 73-page ZIP remains unchanged; bundle these exact notebook artifacts and the verified 75-page proof only after a clean package test.
