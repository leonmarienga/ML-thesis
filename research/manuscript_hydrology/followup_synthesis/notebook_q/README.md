# Appendix Q · Table Q1 reproducibility notebook

Open [the executed notebook](appendix_q.executed.ipynb) for the archived results. This notebook needs only the seven exact artifacts in [INPUTS.json](INPUTS.json), pinned to de5203213320443c6691ba4d3c2c2d6ae7270978. The notebook reconstructs all six Table Q1 rows, all four columns, and seven immutable evidence links. The scope is **archived summary verification**. It does not recover raw gauge timeseries, pair observations anew, rerun the source simulators or optimizers, fit the funding model, inspect FY2025, or touch the current thesis package. The finite-roster audit is recalculated from the fixed audit design. No conclusion on operational performance or participants applies.

## Prepare an exact replay directory

From this companion's directory, stage the seven files from the local parent evidence tree if available:

    python -I -S replay.py stage ../stage reviewer-work

Otherwise populate a clean source directory with the seven repository-relative files listed in INPUTS.json, as exact bytes from the specified commit. An already authorized local Git checkout can extract each using:

    git -C CHECKOUT show de5203213320443c6691ba4d3c2c2d6ae7270978:REPO_RELATIVE_PATH

Preserve each file's repository-relative path under the source directory; redirect Git bytes rather than copying rendered text. Then pass that source directory instead of ../stage to the same staging command. The staging helper validates the file bytes, creates a fresh folder, copies INPUTS.json, and places only pinned files under its stage/ subtree. No retrieval is required by the notebook, and no evidence bytes are duplicated in this companion's versioned files.

## Run all notebook cells, or use a package-free replay

For ordinary Jupyter, copy [the editable source notebook](appendix_q.ipynb) into reviewer-work, open that copy, use a Python 3 kernel whose working directory is reviewer-work, then choose Run All. For the tested shell entry point, execute the same cells in a fresh in-process Jupyter kernel with Python 3.12, nbformat 5.11.1 and ipykernel 6.30.1:

    python -I replay.py jupyter appendix_q.ipynb reviewer-work rebuilt.ipynb
    cmp appendix_q.executed.ipynb rebuilt.ipynb

There is also an independent execution path without installed packages. Run only this trusted notebook:

    python -m venv --without-pip clean-python
    clean-python/bin/python -I -S replay.py standard appendix_q.executed.ipynb reviewer-work

On Windows the virtual-environment interpreter is under clean-python\Scripts. The package-free path does not require Jupyter, and compares all eight stdout streams from the saved notebook.

To compare all reconstructed fields to the pinned manuscript, provide the exact Appendix Q revision (SHA-256 in the receipt; verified from parent patched.md):

    python -I -S verify_manuscript.py appendix_q.ipynb appendix_q.executed.ipynb APPENDIX_Q_MANUSCRIPT.md

## Verified and not verified

[Run receipt](RUN_RECEIPT.json) records byte-identical fresh in-process Jupyter runs and an isolated, package-free standard-library run on a separately staged minimum tree. Both execution paths refused a single appended newline in the staged review ledger; Jupyter produced no replacement notebook. The admission cell also refused an extra staged file. The standard interactive web front end and different operating systems were not exercised; the tested Jupyter path executes the notebook's real code cells in order and validates notebook schema. This does not establish raw-record or instrument provenance beyond the admitted archived artifacts, nor coverage outside the reconstructed table.
