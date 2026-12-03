# Appendix P · offline evidence verification notebook

**Executed companion, separate from the delivered 51-page Word/PDF package.** Open [appendix_p.ipynb](appendix_p.ipynb) to see the captured outputs. The notebook matches the archived Midland catalog values without assigning a forecast score, summarizes the 16 fictional rating scenarios, regenerates the 18 numeric cells of Table P1, recomputes two stock placements at the stated closure probability, and checks the four fictional missing-score masks by enumerating 15 extremal completions. It checks seven input identities before computing. It reads no historical funding labels, participant records, network data or full hydraulic-model archive.

## Reviewer replay

1. If using the portable companion, extract into a new folder. If rebuilding from the repository, stage only the seven exact sources in [INPUTS.json](INPUTS.json) under `inputs/`, using the local filenames given as its keys. The manifest pins each path, commit and Git blob. Keep `INPUTS.json` next to `inputs/`.
2. For a standard-library replay use Python 3.12 or compatible:

       python -m venv --without-pip clean_env
       clean_env/bin/python -I -S replay.py standard appendix_p.ipynb .

   On Windows the virtual environment interpreter is under `clean_env\Scripts`. The command executes the notebook's code cells and compares their outputs with the saved Jupyter streams. Run it only on this trusted notebook.
3. To reexecute Jupyter, use Python 3.12 with ipykernel 6.30.1 and nbformat 5.11.1, or open the notebook in a compatible Python kernel with the same directory:

       python -I replay.py jupyter appendix_p.ipynb . reexecuted.ipynb

   The prescribed driver uses a fresh in-process Jupyter kernel (no network listener). A full environment package list is not needed for the separate standard-library replay. This is not a full historical model retraining environment.

The [run receipt](RUN_RECEIPT.json) records the tested environment and SHA-256. Both fresh Jupyter runs matched byte for byte; the standard-library replay used a new environment without installed packages and matched all six streams in a newly staged directory. Appending a newline to the fictional screen ledger triggered a mismatch before any results. A subprocess kernel was first attempted; socket creation was unavailable in this environment. The supported in-process execution path succeeded. No capture of live rainfall or forecast skill, software deployment, participant result, embargo access, or change to the fixed review archive.
